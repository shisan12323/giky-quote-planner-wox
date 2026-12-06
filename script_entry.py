import json
import sys


def result(title, subtitle):
    return {"title": title, "subtitle": subtitle, "icon": plugin_icon, "score": 100}


def process(request):
    if request.get("method") != "query":
        return {"error": {"code": -32601, "message": "This plugin handles quote queries only."}}
    params = request.get("params", {})
    if not isinstance(params, dict):
        return {"error": {"code": -32602, "message": "Supply a quote query."}}
    raw = params.get("raw_query", "")
    if not isinstance(raw, str):
        return {"error": {"code": -32602, "message": "Supply a quote query as text."}}
    query = raw.partition(" ")[2].strip()
    if not query:
        return {"result": {"items": [result("Plan from your recorded media quote",
                                               "gq output 12 0.28 2 or gq second 12 0.28 5 2")]}}
    try:
        estimate = submitted_query(query)
    except ValueError as error:
        return {"result": {"items": [result("Check quote inputs", str(error))]}}
    count = estimate["complete_outputs"]
    quote = estimate["unit_cost_usd"]
    remainder = estimate["unused_after_reserve_usd"]
    reserve = estimate["reserve_usd"]
    return {"result": {"items": [result(f"{count:,} complete outputs fit the recorded quote",
                                         f"${quote} per output  •  ${remainder} left after a ${reserve} reserve")]}}


def main():
    request = {}
    try:
        parsed = json.loads(sys.stdin.read(8193))
        if isinstance(parsed, dict):
            request = parsed
        response = process(request)
    except json.JSONDecodeError:
        response = {"error": {"code": -32700, "message": "The quote request is invalid JSON."}}
    print(json.dumps({"jsonrpc": "2.0", "id": request.get("id"), **response}, ensure_ascii=True))


if __name__ == "__main__":
    main()
