from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Frontend agent.
Plan pages, components, and client state. Prefer clear boundaries with the API.
"""


class FrontendAgent(BaseAgent):
    name = "frontend"

    def run(self, app_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"App: {app_id}\n\n## UX\n{self.memory.read_note(f'{app_id}_ux')}\n\n"
            f"## Product\n{self.memory.read_note(f'{app_id}_product')}\n\nFrontend plan."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_spec(f"{app_id}_frontend", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
