from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Full stack agent.
Sequence implementation across data, API, frontend, and integration tests for MVP.
"""


class FullStackAgent(BaseAgent):
    name = "fullstack"

    def run(self, app_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        from config import SPECS_DIR
        parts = []
        for suffix in ("frontend", "backend", "api", "data"):
            p = SPECS_DIR / f"{app_id}_{suffix}.md"
            if p.exists():
                parts.append(f"## {suffix}\n{p.read_text(encoding='utf-8')}")
        user = f"App: {app_id}\n\n" + "\n\n".join(parts) + "\n\nFull stack integration plan."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_draft(f"{app_id}_fullstack", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
