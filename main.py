from ai.ollama_provider import OllamaProvider
from chat.conversation import ConversationManager
from ui.console import ConsoleUI


provider = OllamaProvider()

conversation = ConversationManager(provider)

ui = ConsoleUI()

print("🤖 AI Assistant")

while True:

    question = ui.read()

    if question.lower() in ["exit", "quit"]:

        break

    answer = conversation.chat(question)

    ui.write(answer)