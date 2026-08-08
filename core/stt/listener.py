"""Local STT wrapper."""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Literal

try:
  import openai  # type: ignore[import-untyped]
except Exception:  # pragma: no cover - optional dep
  openai = None  # type: ignore[misc,assignment]

@dataclass
class SttResult:
  text: str
  language: str
  duration_ms: int = 0

class SttListener:
  def __init__(self, model: str | None = None) -> None:
    self.model = model or os.environ.get("LSS_STT_MODEL", "whisper-1")

  def transcribe(self, audio_path: str, language: str = "en") -> SttResult:
    if openai is None:
      raise RuntimeError("openai package required for STT")
    client = openai.OpenAI()
    with open(audio_path, "rb") as f:
      transcript = client.audio.transcriptions.create(model=self.model, file=f, language=language)
    return SttResult(text=(transcript.text or "").strip(), language=language)
