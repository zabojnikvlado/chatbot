from config import Config
from memory.history import ConversationMemory


class ConversationManager:
    def __init__(self, provider, system_prompt):

        self.provider = provider

        self.messages = [{"role": "system", "content": system_prompt}]

    def chat(self, question: str):

        self.messages.append({"role": "user", "content": question})

        answer = self.provider.ask(self.messages)

        self.messages.append({"role": "assistant", "content": answer})

        return answer
