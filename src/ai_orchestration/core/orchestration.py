from typing import List
from .base_agent import Agent, Message

class Orchestrator:
    def __init__(self, agents: List[Agent]):
        self.agents = agents

    def run_cycle(self, initial_message: str, rounds: int = 2):
        msg = Message(sender="user", content=initial_message)
        for i in range(rounds):
            for agent in self.agents:
                msg = agent.respond(msg)
                print(f"[{agent.name}] → {msg.content}")
        return msg
