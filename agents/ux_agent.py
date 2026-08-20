from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the UX designer agent.
Describe main flows, layout regions, and basic accessibility notes. No visual mock binary files.
"""


class UXAgent(BaseAgent):
    name = "ux"

    def run(self, app_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"App: {app_id}\n\n## Product\n{self.memory.read_note(f'{app_id}_product')}\n\nUX design notes."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{app_id}_ux", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
