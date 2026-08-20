from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from config import AgentConfig
from memory import WebMemory
from llm_client import LLMClient
from agents.product_agent import ProductAgent
from agents.ux_agent import UXAgent
from agents.frontend_agent import FrontendAgent
from agents.backend_agent import BackendAgent
from agents.api_agent import APIAgent
from agents.data_agent import DataAgent
from agents.fullstack_agent import FullStackAgent
from agents.reviewer_agent import ReviewerAgent


@dataclass
class AppRunReport:
    app_id: str
    steps: List[str] = field(default_factory=list)
    ok: bool = True

    def log(self, msg: str) -> None:
        self.steps.append(msg)
        print(f"[fullstack-web] {msg}")


class WebOrchestrator:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.config.ensure_dirs()
        self.memory = WebMemory()
        self.llm = LLMClient(self.config)
        self.product = ProductAgent(self.config, self.memory, self.llm)
        self.ux = UXAgent(self.config, self.memory, self.llm)
        self.frontend = FrontendAgent(self.config, self.memory, self.llm)
        self.backend = BackendAgent(self.config, self.memory, self.llm)
        self.api = APIAgent(self.config, self.memory, self.llm)
        self.data = DataAgent(self.config, self.memory, self.llm)
        self.fullstack = FullStackAgent(self.config, self.memory, self.llm)
        self.reviewer = ReviewerAgent(self.config, self.memory, self.llm)

    def run(self, app_id: str, *, ship: bool = False) -> AppRunReport:
        report = AppRunReport(app_id=app_id)
        pipeline = [
            ("product", lambda: self.product.run(app_id)),
            ("ux", lambda: self.ux.run(app_id)),
            ("frontend", lambda: self.frontend.run(app_id)),
            ("backend", lambda: self.backend.run(app_id)),
            ("api", lambda: self.api.run(app_id)),
            ("data", lambda: self.data.run(app_id)),
            ("fullstack", lambda: self.fullstack.run(app_id)),
            ("reviewer", lambda: self.reviewer.run(app_id)),
        ]
        for name, fn in pipeline:
            r = fn()
            report.log(f"{name}: {'ok' if r.ok else 'FAIL'}")
            if not r.ok:
                report.ok = False
                return report
        if ship:
            self.memory.write_export(
                f"{app_id}_APPROVED_TO_BUILD.txt",
                f"Human approved specs for {app_id}. Implementation still human owned.\n",
            )
            report.log("APPROVED TO BUILD flag written")
        else:
            report.log("HUMAN SHIP GATE: review web_pack.md then --ship if approving build")
        return report
