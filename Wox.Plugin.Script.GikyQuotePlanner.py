#!/usr/bin/env python3
# {
#   "Id": "e00fb8cf-f6d1-4359-93a6-ae49aaa613e7",
#   "TriggerKeywords": [
#     "gq"
#   ],
#   "Name": "Giky Quote Planner",
#   "Description": "Estimate complete media outputs from a recorded USD quote and a budget reserve.",
#   "Author": "Giky API",
#   "Version": "0.1.0",
#   "MinWoxVersion": "2.5.1",
#   "Runtime": "script",
#   "Website": "https://gikyapi.com/",
#   "Icon": "base64:data:image/png;base64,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",
#   "SupportedOS": [
#     "Linux"
#   ]
# }

from decimal import Decimal
import re


decimal_pattern = re.compile(r"[0-9]{1,7}(?:\.[0-9]{1,6})?\Z")
dollar_limit = Decimal("1000000")


def decimal_input(text, name, lower, upper):
    if not isinstance(text, str) or not decimal_pattern.fullmatch(text):
        raise ValueError(f"Enter {name} as a decimal with up to six fractional digits.")
    value = Decimal(text)
    if not lower <= value <= upper:
        raise ValueError(f"Enter {name} between {lower:f} and {upper:f}.")
    return value


def decimal_string(value):
    fixed = format(value, "f")
    return fixed.rstrip("0").rstrip(".") if "." in fixed else fixed


def plan_saved_quote(mode, budget, rate, reserve="0", seconds=None):
    if mode == "output" and seconds is None:
        duration = Decimal("1")
    elif mode == "second":
        duration = decimal_input(seconds, "duration in seconds", Decimal("0.01"), Decimal("3600"))
    else:
        raise ValueError("Use output mode with no duration or second mode with a duration.")

    cap = decimal_input(budget, "budget in USD", Decimal("0"), dollar_limit)
    price = decimal_input(rate, "recorded price in USD", Decimal("0.000001"), dollar_limit)
    reserved = decimal_input(reserve, "reserve in USD", Decimal("0"), cap)
    unit = price * duration
    total_available = cap - reserved
    count = int(total_available // unit)
    return {
        "complete_outputs": count,
        "unit_cost_usd": decimal_string(unit),
        "unused_after_reserve_usd": decimal_string(total_available - count * unit),
        "reserve_usd": decimal_string(reserved),
    }


def submitted_query(text):
    if len(text) > 128:
        raise ValueError("Use a short quote query.")
    words = text.split()
    if len(words) in (3, 4) and words[0] == "output":
        mode, budget, rate, *reserve = words
        return plan_saved_quote(mode, budget, rate, reserve[0] if reserve else "0")
    if len(words) in (4, 5) and words[0] == "second":
        mode, budget, rate, duration, *reserve = words
        return plan_saved_quote(mode, budget, rate, reserve[0] if reserve else "0", seconds=duration)
    raise ValueError("Use gq output 12 0.28 2 or gq second 12 0.28 5 2.")


plugin_icon = 'base64:data:image/png;base64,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'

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
