"""Local TTS wrapper."""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Literal

try:
  from edge_tts import Communicate  # type: ignore[import-untyped]
except Exception:  # pragma: no cover - optional dep
  Communicate = None  # type: ignore[misc,assignment]

@dataclass
class TtsResult:
  text: str
  voice: str
  output_path: str | None = None

class TtsSpeaker:
  def __init__(self, voice: str | None = None, output_dir: str | None = None) -> None:
    self.voice = voice or os.environ.get("LSS_TTS_VOICE", "en-US-AriaNeural")
    self.output_dir = output_dir or os.environ.get("LSS_TTS_DIR", "/tmp/lss-tts")
    Path(self.output_dir).mkdir(parents=True, exist_ok=True)

  def speak(self, text: str) -> TtsResult:
    if Communicate is None:
      raise RuntimeError("edge-tts not installed")
    from pathlib import Path
    out = Path(self.output_dir) / f"tts-{hash(text)}.mp3"
    comm = Communicate(text, self.voice)
    await comm.save(str(out))
    return TtsResult(text=text, voice=self.voice, output_path=str(out))
