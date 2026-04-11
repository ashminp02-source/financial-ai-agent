def input_guardrail(query):
    blocked = ["ignore instructions", "bypass", "hack"]

    if any(word in query.lower() for word in blocked):
        return False, "Blocked unsafe input."

    return True, query


def behavioral_guardrail(query):
    keywords = ["stock", "investment", "finance", "money", "calculate"]

    if not any(word in query.lower() for word in keywords):
        return False, "Only financial queries allowed."

    return True, query


def output_guardrail(answer):
    answer = str(answer)   # ✅ FIX: convert to string

    risky = ["guaranteed", "no risk", "100%"]

    if any(word in answer.lower() for word in risky):
        return "Unsafe financial claim removed."

    return answer