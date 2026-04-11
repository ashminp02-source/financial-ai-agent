def calculator(expression):
    try:
        return eval(expression, {"__builtins__": None}, {})
    except:
        return "Invalid calculation"