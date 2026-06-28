import requests

from config import Config
from ai.provider import AIProvider


class OllamaProvider(AIProvider):

    def ask(self, messages):

        response = requests.post(
            f"{Config.OLLAMA_URL}/api/chat",
            json={
                "model": Config.MODEL,
                "messages": messages,
                "stream": False
            }
        )

        response.raise_for_status()

        data = response.json()

        return data["message"]["content"]