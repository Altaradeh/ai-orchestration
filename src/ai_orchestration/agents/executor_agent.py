from ..core.base_agent import Agent, Message

class ExecutorAgent(Agent):
    def role(self) -> str:
        return "Executor Agent: performs the steps given by the planner."

    def respond(self, message: Message) -> Message:
        exec_prompt = f"""
You are an executor.
Follow the given plan and produce the final answer or result.

Plan:
{message.content}
"""
        response = self.client.responses.create(
            model=self.model,
            input=exec_prompt
        )
        return Message(sender=self.name, content=response.output_text.strip())
