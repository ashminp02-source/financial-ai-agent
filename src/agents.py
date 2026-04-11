from tools import calculator


def planner_agent(query):
    if any(op in query for op in ["+", "-", "*", "/"]):
        return "calculator"
    return "advisor"


def advisor_logic(query):
    return "Basic advice: diversify your investments and manage risk."


def executor_agent(task, query):
    if task == "calculator":
        expr = query.replace("calculate", "")
        return calculator(expr)

    return advisor_logic(query)


def critic_agent(answer):
    return True, answer