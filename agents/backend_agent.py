from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Backend agent.
Plan services, auth boundary, and server responsibilities for the web app.
"""


class BackendAgent(BaseAgent):
    name = "backend"

    def run(self, app_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"App: {app_id}\n\n## Product\n{self.memory.read_note(f'{app_id}_product')}\n\nBackend plan."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_spec(f"{app_id}_backend", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
