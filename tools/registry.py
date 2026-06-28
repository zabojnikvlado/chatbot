class ToolRegistry:
    def __init__(self):
        self.tools = {}

    def register(self, name: str, func):
        self.tools[name] = func

    def run(self, name: str, *args, **kwargs):
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' neexistuje")

        return self.tools[name](*args, **kwargs)

    def list_tools(self):
        return list(self.tools.keys())
