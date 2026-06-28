from core.prompt_manager import PromptManager
from chat.conversation import ConversationManager
from ai.ollama_provider import OllamaProvider
from tools.registry import ToolRegistry
import tools.basic_tools as bt


class Application:
    def __init__(self):

        # ---------------- UI (zatiaľ console) ----------------
        self.ui = None

        # ---------------- PROMPTS ----------------
        self.prompt_manager = PromptManager()
        system_prompt = self.prompt_manager.load("system")

        # ---------------- LLM PROVIDER ----------------
        self.provider = OllamaProvider()

        # ---------------- CONVERSATION ENGINE ----------------
        self.conversation = ConversationManager(
            provider=self.provider, system_prompt=system_prompt
        )

        # ---------------- TOOLS ----------------
        self.tools = ToolRegistry()
        self._register_tools()

        # optional: mode (nateraz pripravené)
        self.mode = None

    # =========================================================
    # TOOLS SETUP
    # =========================================================
    def _register_tools(self):

        self.tools.register("time", bt.get_time)
        self.tools.register("echo", bt.echo)
        self.tools.register("add", bt.add)

    # =========================================================
    # RUNTIME LOOP
    # =========================================================
    def run(self):

        print("🤖 AI Chatbot ready (type 'exit' to quit)")

        while True:
            user_input = input("Ty: ")

            if user_input.lower() == "exit":
                print("👋 Bye")
                break

            # zatiaľ len čistý chat (tool calling príde neskôr)
            response = self.conversation.chat(user_input)

            print("Bot:", response)

    # =========================================================
    # FUTURE: MODE SYSTEM (už pripravené)
    # =========================================================
    def set_mode(self, mode: str):

        available = self.prompt_manager.list_prompts()

        if mode not in available:
            raise ValueError(f"Neznámy mode: {mode}")

        self.mode = mode

        system_prompt = self.prompt_manager.build_system_prompt(mode)

        self.conversation.messages[0] = {"role": "system", "content": system_prompt}
