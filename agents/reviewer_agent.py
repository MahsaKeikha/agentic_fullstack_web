from agents.base import BaseAgent, AgentResult
from tools.checklist_tools import load_checklist, checklist_report

SYSTEM = """You are the Reviewer agent for web full stack specs.
Check consistency across UX, frontend, backend, API, and data. Recommend ship or revise.
"""


class ReviewerAgent(BaseAgent):
    name = "reviewer"

    def run(self, app_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        from config import DRAFTS_DIR

        fs = (
            (DRAFTS_DIR / f"{app_id}_fullstack.md").read_text(encoding="utf-8")
            if (DRAFTS_DIR / f"{app_id}_fullstack.md").exists()
            else ""
        )
        user = (
            f"App: {app_id}\n\n## UX\n{self.memory.read_note(f'{app_id}_ux')}\n\n"
            f"## Full stack\n{fs}\n\nSpec review."
        )
        resp = self._complete(SYSTEM, user)
        items = load_checklist("ship_gate.md")
        text = resp.text + ("\n\n" + checklist_report(items) if items else "")
        path = self.memory.write_export(f"{app_id}_web_pack.md", text)
        result.output = text
        result.artifacts["path"] = str(path)
        result.add("review complete. human ship gate required")
        return result
