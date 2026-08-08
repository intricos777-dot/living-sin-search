"""Optional web search fallback."""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Sequence

try:
  import requests  # type: ignore[import-untyped]
except Exception:  # pragma: no cover
  requests = None  # type: ignore[assignment]

@dataclass
class WebResult:
  title: str
  url: str
  snippet: str

class WebSearch:
  def __init__(self, engine: str | None = None) -> None:
    self.engine = engine or os.environ.get("LSS_WEB_ENGINE", "none")

  def search(self, query: str, limit: int = 5) -> list[WebResult]:
    if self.engine == "none" or requests is None:
      return []
    # placeholder: wire to your preferred search API
    return []
