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
