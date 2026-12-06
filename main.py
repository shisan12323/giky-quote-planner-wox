from wox_plugin import (
    InvokePluginToolHandlerResult,
    PluginToolAnnotations,
    PluginToolDescriptor,
    PluginToolError,
    QueryResponse,
    RegisterPluginToolOption,
    Result,
    WoxImage,
)

from .plan import plan_saved_quote, submitted_query


icon = WoxImage.new_relative("Images/quote.png")


class QuotePlanner:
    async def init(self, ctx, params):
        self.api = params.api
        registration = await self.api.register_plugin_tool(ctx, RegisterPluginToolOption(
            tool=PluginToolDescriptor(
                name="plan_saved_quote",
                description="Compute whole output capacity for a supplied USD quote and reserve. Uses supplied values only.",
                input_schema={
                    "type": "object",
                    "properties": {
                        "mode": {"type": "string", "enum": ["output", "second"]},
                        "budget": {"type": "string", "maxLength": 15},
                        "rate": {"type": "string", "maxLength": 15},
                        "reserve": {"type": "string", "maxLength": 15},
                        "seconds": {"type": "string", "maxLength": 15},
                    },
                    "required": ["mode", "budget", "rate"],
                    "additionalProperties": False,
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "complete_outputs": {"type": "integer", "minimum": 0},
                        "unit_cost_usd": {"type": "string"},
                        "unused_after_reserve_usd": {"type": "string"},
                        "reserve_usd": {"type": "string"},
                    },
                    "required": ["complete_outputs", "unit_cost_usd", "unused_after_reserve_usd", "reserve_usd"],
                    "additionalProperties": False,
                },
                annotations=PluginToolAnnotations(read_only=True, destructive=False, idempotent=True, requires_ui=False),
            ),
            handler=self.invoke_saved_quote,
        ))
        if registration.error:
            raise RuntimeError(registration.error.message)

    @staticmethod
    def invoke_saved_quote(_ctx, option):
        try:
            return InvokePluginToolHandlerResult(output=plan_saved_quote(**option.arguments))
        except ValueError as error:
            return InvokePluginToolHandlerResult(error=PluginToolError(code="INVALID_QUOTE", message=str(error)))

    async def query(self, _ctx, query):
        if not query.search.strip():
            return QueryResponse(results=[Result(
                title="Plan from your recorded media quote",
                sub_title="gq output 12 0.28 2 or gq second 12 0.28 5 2",
                icon=icon,
            )])
        try:
            estimate = submitted_query(query.search)
        except ValueError as error:
            return QueryResponse(results=[Result(title="Check quote inputs", sub_title=str(error), icon=icon)])
        count = estimate["complete_outputs"]
        quote = estimate["unit_cost_usd"]
        remainder = estimate["unused_after_reserve_usd"]
        reserve = estimate["reserve_usd"]
        return QueryResponse(results=[Result(
            title=f"{count:,} complete outputs fit the recorded quote",
            sub_title=f"${quote} per output  •  ${remainder} left after a ${reserve} reserve",
            icon=icon,
        )])


plugin = QuotePlanner()
