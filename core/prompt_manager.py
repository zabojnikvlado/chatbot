from pathlib import Path


class PromptManager:
    def __init__(self, prompts_dir: str = "prompts"):
        self.prompts_dir = Path(prompts_dir)

        if not self.prompts_dir.exists():
            raise FileNotFoundError(f"Prompts folder neexistuje: {self.prompts_dir}")

    def load(self, name: str) -> str:
        file_path = self.prompts_dir / f"{name}.txt"

        if not file_path.exists():
            raise FileNotFoundError(f"Prompt '{name}' neexistuje v {self.prompts_dir}")

        return file_path.read_text(encoding="utf-8")

    def list_prompts(self) -> list[str]:
        return [f.stem for f in self.prompts_dir.glob("*.txt")]

    def build_system_prompt(self, mode: str | None = None) -> str:
        """
        Vytvorí finálny system prompt:
        - základný system prompt
        - + voliteľný mode prompt (security, elastic, etc.)
        """

        base_prompt = self.load("system")

        if mode:
            mode_prompt = self.load(mode)
            return base_prompt + "\n\n" + mode_prompt

        return base_prompt

    def has_prompt(self, name: str) -> bool:
        """Overí či prompt existuje bez crashu"""
        return (self.prompts_dir / f"{name}.txt").exists()
