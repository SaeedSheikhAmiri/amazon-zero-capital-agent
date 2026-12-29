from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass, fields
from pathlib import Path

AGENT_DIR = Path(__file__).resolve().parent
REPO_DIR = AGENT_DIR.parent
DATA_DIR = AGENT_DIR / "data"
PROMPTS_DIR = AGENT_DIR / "prompts"

MARKETPLACES = {
    "amazon.com": {"label": "United States", "currency": "USD"},
    "amazon.co.uk": {"label": "United Kingdom", "currency": "GBP"},
    "amazon.de": {"label": "Germany", "currency": "EUR"},
    "amazon.ca": {"label": "Canada", "currency": "CAD"},
    "amazon.ae": {"label": "United Arab Emirates", "currency": "AED"},
    "amazon.com.tr": {"label": "Turkey", "currency": "TRY"},
}


def workspace_dir() -> Path:
    """Workspace root. Override with AMAZON_AGENT_HOME (used by tests and CI)."""
    override = os.environ.get("AMAZON_AGENT_HOME")
    if override:
        return Path(override).expanduser().resolve()
    return (Path.cwd() / "workspace").resolve()


def ensure_workspace(ws: Path | None = None) -> Path:
    ws = ws or workspace_dir()
    for sub in ("articles", "briefs", "dist"):
        (ws / sub).mkdir(parents=True, exist_ok=True)
    return ws


def load_dotenv(ws: Path | None = None) -> None:
    """Load KEY=VALUE lines from workspace/.env into os.environ (existing env wins)."""
    path = (ws or workspace_dir()) / ".env"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


@dataclass
class Config:
    marketplace: str = "amazon.com"
    tracking_id: str = ""
    site_url: str = "https://example.com"
    site_name: str = "Smart Picks"
    tagline: str = "independent, research-based buying guides"
    niche: str = ""
    eligibility_confirmed: bool = False
    llm_base_url: str = "https://api.openai.com/v1"
    llm_model: str = ""
    llm_api_key_env: str = "OPENAI_API_KEY"
    seed_keywords: str = ""
    github_repo: str = ""
    github_branch: str = "main"
    github_token_env: str = "GITHUB_TOKEN"
    auto_publish: bool = False

    @property
    def domain(self) -> str:
        return self.marketplace

    @property
    def site_origin(self) -> str:
        return self.site_url.rstrip("/")

    def to_dict(self) -> dict:
        return asdict(self)

    def save(self, ws: Path | None = None) -> Path:
        ws = ensure_workspace(ws)
        path = ws / "config.json"
        path.write_text(json.dumps(self.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
        return path

    @classmethod
    def load(cls, ws: Path | None = None) -> "Config":
        path = (ws or workspace_dir()) / "config.json"
        if not path.exists():
            raise FileNotFoundError(
                f"Config not found at {path}. Run `python -m agent init` first."
            )
        raw = json.loads(path.read_text(encoding="utf-8"))
        known = {f.name for f in fields(cls)}
        return cls(**{k: v for k, v in raw.items() if k in known})

    def update(self, ws: Path | None = None, **changes) -> "Config":
        for key, value in changes.items():
            if value is not None and hasattr(self, key):
                setattr(self, key, value)
        self.save(ws)
        return self
