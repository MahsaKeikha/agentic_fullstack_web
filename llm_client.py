from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict
from config import AgentConfig, DEFAULT_MODEL, MAX_TOKENS


@dataclass
class LLMResponse:
    text: str
    model: str
    offline: bool
    usage: Dict[str, int]


class LLMClient:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.offline = config.offline or not (
            config.api_key or os.getenv("ANTHROPIC_API_KEY")
        )
        self._client = None
        if not self.offline:
            try:
                import anthropic

                self._client = anthropic.Anthropic(
                    api_key=config.api_key or os.getenv("ANTHROPIC_API_KEY")
                )
            except Exception:
                self.offline = True

    def complete(self, system: str, user: str, **kwargs) -> LLMResponse:
        if self.offline:
            return self._offline(system, user)
        model = kwargs.get("model") or self.config.model or DEFAULT_MODEL
        msg = self._client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens") or self.config.max_tokens or MAX_TOKENS,
            temperature=self.config.temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        text = "".join(b.text for b in msg.content if hasattr(b, "text"))
        return LLMResponse(
            text=text,
            model=model,
            offline=False,
            usage={
                "input_tokens": getattr(msg.usage, "input_tokens", 0),
                "output_tokens": getattr(msg.usage, "output_tokens", 0),
            },
        )

    def _offline(self, system: str, user: str) -> LLMResponse:
        role = "general"
        s = system.lower()
        for key in ("product", "ux", "front", "back", "api", "data", "full", "review"):
            if key in s:
                role = {
                    "front": "frontend",
                    "back": "backend",
                    "full": "fullstack",
                    "review": "reviewer",
                }.get(key, key)
                break
        m = re.search(r"app[:\s]+([^\n]+)", user, re.I)
        app = m.group(1).strip()[:40] if m else "app"
        templates = {
            "product": (
                f"## Product ({app})\n- Goal: simple task board for small teams\n"
                f"- Users: members and admins\n- Non goals: mobile native app in v1\n"
            ),
            "ux": (
                f"## UX ({app})\n- Flows: list boards, open board, add card\n"
                f"- Layout: top nav, board columns, card modal\n"
                f"- A11y: keyboard focus, labels on controls\n"
            ),
            "frontend": (
                f"## Frontend ({app})\n- Pages: /boards, /boards/:id\n"
                f"- Components: Board, Column, Card, CardForm\n"
                f"- State: board data from API, optimistic add card\n"
            ),
            "backend": (
                f"## Backend ({app})\n- Services: boards, cards, auth session\n"
                f"- Auth: session cookie for v1\n- Jobs: none required for MVP\n"
            ),
            "api": (
                f"## API ({app})\n- GET /api/boards\n- GET /api/boards/:id\n"
                f"- POST /api/boards/:id/cards\n- Errors: 401, 404, 422 with code field\n"
            ),
            "data": (
                f"## Data ({app})\n- Board(id, name, owner_id)\n"
                f"- Card(id, board_id, title, column, position)\n"
                f"- User(id, email)\n"
            ),
            "fullstack": (
                f"## Full stack sequence ({app})\n"
                f"1. Data model and migrations\n2. API read paths\n"
                f"3. Frontend board view\n4. Create card end to end\n"
            ),
            "reviewer": (
                f"## Review ({app})\n- Specs consistent: yes (offline)\n"
                f"- Ready to implement: pending human approval\n"
            ),
            "general": f"[offline fullstack] {user[:200]}\n",
        }
        text = templates.get(role, templates["general"])
        return LLMResponse(
            text=text,
            model="offline-standin",
            offline=True,
            usage={"input_tokens": 0, "output_tokens": len(text.split())},
        )
