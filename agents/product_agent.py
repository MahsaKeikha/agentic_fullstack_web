from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Product agent for a web app.
Clarify goals, users, scope, and non goals from the brief. Do not invent stakeholders.
"""


class ProductAgent(BaseAgent):
    name = "product"

    def run(self, app_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        brief = self.memory.read_brief(app_id)
        if not brief:
            result.ok = False
            result.output = f"Brief for {app_id} not found"
            return result
        resp = self._complete(SYSTEM, f"App: {app_id}\n\n{brief}\n\nProduct scope.")
        path = self.memory.write_note(f"{app_id}_product", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
