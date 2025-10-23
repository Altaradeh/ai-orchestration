from ..core.base_agent import Agent, Message

class PlannerAgent(Agent):
    def role(self) -> str:
        return "Planner Agent: designs a plan of action based on a task."

    def respond(self, message: Message) -> Message:
        plan_prompt = f"""
You are a planning agent.
Given this user request, outline clear steps that an executor can follow.

Request:
{message.content}
"""
        response = self.client.responses.create(
            model=self.model,
            input=plan_prompt
        )
        return Message(sender=self.name, content=response.output_text.strip())
