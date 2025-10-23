from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

class RouterAgent:
    def __init__(self, model_name="gpt-4o-mini"):
        self.llm = ChatOpenAI(model=model_name, temperature=0)
        self.prompt = ChatPromptTemplate.from_template("""
You are an orchestration router. Your job is to decide what task should run next
based on the current task result and workflow context.

Available tasks: {available_tasks}
Current task: {current_task}
Result summary: {result}

Respond ONLY with the next task name from the list, or "END" if the process should stop.
        """)

    def decide_next(self, current_task: str, result: str, available_tasks: list[str]) -> str:
        chain = self.prompt | self.llm
        response = chain.invoke({
            "current_task": current_task,
            "result": result[:300],
            "available_tasks": ", ".join(available_tasks)
        })

        # Normalize content safely
        content = response.content
        if isinstance(content, list):
            content = " ".join(
                c.get("text", "") if isinstance(c, dict) else str(c)
                for c in content
            )

        return str(content).strip()
