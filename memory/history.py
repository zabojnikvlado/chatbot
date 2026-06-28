from config import Config


class ConversationMemory:

    def __init__(self):

        self.messages = [
            {
                "role": "system",
                "content": Config.SYSTEM_PROMPT
            }
        ]

    def add_user_message(self, text):

        self.messages.append(
            {
                "role": "user",
                "content": text
            }
        )

    def add_assistant_message(self, text):

        self.messages.append(
            {
                "role": "assistant",
                "content": text
            }
        )

    def get_messages(self):

        return self.messages

    def clear(self):

        self.messages = [
            {
                "role": "system",
                "content": Config.SYSTEM_PROMPT
            }
        ]