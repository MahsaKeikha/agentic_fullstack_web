from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Data agent.
Propose entities, keys, and storage notes aligned to the API.
"""


class DataAgent(BaseAgent):
    name = "data"

    def run(self, app_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        from config import SPECS_DIR
        api = (SPECS_DIR / f"{app_id}_api.md").read_text(encoding="utf-8") if (SPECS_DIR / f"{app_id}_api.md").exists() else ""
        user = f"App: {app_id}\n\n## API\n{api}\n\nData model."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_spec(f"{app_id}_data", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
