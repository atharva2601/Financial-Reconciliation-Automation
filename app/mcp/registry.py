class MCPRegistry:
    def __init__(self):
        self.tools = {}

    def register(self, name, tool):
        self.tools[name] = tool

    def require(self, *names):
        for n in names:
            if n not in self.tools:
                raise RuntimeError(f"MCP tool missing: {n}")
