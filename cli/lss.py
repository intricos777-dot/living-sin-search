#!/usr/bin/env python3
"""Living Sin Search CLI."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.index.indexer import RepoIndexer
from core.retrieval.retriever import Retriever
from core.generation.generator import OllamaGenerator

def main(argv: list[str] | None = None) -> int:
  argv = argv or sys.argv[1:]
  if not argv:
    print("Usage: lss <query> [paths...]")
    return 0
  query = argv[0]
  paths = argv[1:] or [str(Path.home() / "Projects")]
  retriever = Retriever()
  for path in paths:
    retriever.add(path)
  docs = retriever.query(query, limit=5)
  context = [d.content for d in docs]
  generator = OllamaGenerator()
  result = generator.generate(query, context=context)
  print(result.answer)
  return 0

if __name__ == "__main__":
  raise SystemExit(main())
