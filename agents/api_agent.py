from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the API agent.
Specify key HTTP routes, payloads, and error shape. Keep the contract minimal for MVP.
"""


class APIAgent(BaseAgent):
    name = "api"

    def run(self, app_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        from config import SPECS_DIR
        fe = (SPECS_DIR / f"{app_id}_frontend.md").read_text(encoding="utf-8") if (SPECS_DIR / f"{app_id}_frontend.md").exists() else ""
        be = (SPECS_DIR / f"{app_id}_backend.md").read_text(encoding="utf-8") if (SPECS_DIR / f"{app_id}_backend.md").exists() else ""
        user = f"App: {app_id}\n\n## Frontend\n{fe}\n\n## Backend\n{be}\n\nAPI contract."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_spec(f"{app_id}_api", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
