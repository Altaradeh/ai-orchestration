from abc import ABC, abstractmethod
from openai import OpenAI
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

class Message(BaseModel):
    sender: str
    content: str

class Agent(ABC):
    def __init__(self, name: str, model: str = "gpt-4o-mini"):
        self.name = name
        self.model = model
        self.client = OpenAI()

    @abstractmethod
    def role(self) -> str:
        pass

    def respond(self, message: Message) -> Message:
        response = self.client.responses.create(
            model=self.model,
            input=f"{self.role()} received message: {message.content}"
        )
        return Message(sender=self.name, content=response.output_text.strip())
