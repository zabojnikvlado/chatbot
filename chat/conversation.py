from config import Config
from memory.history import ConversationMemory


class ConversationManager:

    def __init__(self, provider):

        self.provider = provider

        self.memory = ConversationMemory()

    def chat(self, question):

        self.memory.add_user_message(question)

        answer = self.provider.ask(
            self.memory.get_messages()
        )

        self.memory.add_assistant_message(answer)

        return answer
        