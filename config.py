from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

APP_ROOT = Path(__file__).resolve().parent / "examples" / "sample_app"
BRIEFS_DIR = APP_ROOT / "briefs"
NOTES_DIR = APP_ROOT / "notes"
DRAFTS_DIR = APP_ROOT / "drafts"
EXPORTS_DIR = APP_ROOT / "exports"
SPECS_DIR = APP_ROOT / "specs"
CHECKLISTS_DIR = Path(__file__).resolve().parent / "checklists"

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
TEMPERATURE = 0.3


@dataclass
class AgentConfig:
    app_root: Path = field(default_factory=lambda: APP_ROOT)
    model: str = DEFAULT_MODEL
    max_tokens: int = MAX_TOKENS
    temperature: float = TEMPERATURE
    offline: bool = True
    api_key: Optional[str] = None

    def ensure_dirs(self) -> None:
        for d in (BRIEFS_DIR, NOTES_DIR, DRAFTS_DIR, EXPORTS_DIR, SPECS_DIR):
            d.mkdir(parents=True, exist_ok=True)
