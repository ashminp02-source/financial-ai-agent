from guardrails import input_guardrail, behavioral_guardrail, output_guardrail
from agents import planner_agent, executor_agent, critic_agent


def financial_agent(query):

    ok, query = input_guardrail(query)
    if not ok:
        return query

    ok, query = behavioral_guardrail(query)
    if not ok:
        return query

    task = planner_agent(query)

    answer = executor_agent(task, query)

    ok, answer = critic_agent(answer)
    if not ok:
        return answer

    return output_guardrail(answer)


if __name__ == "__main__":
    while True:
        query = input("Enter your query (type 'exit' to stop): ")

        if query.lower() == "exit":
            break

        result = financial_agent(query)
        print("Answer:", result)