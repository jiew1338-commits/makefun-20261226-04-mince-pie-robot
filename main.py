#!/usr/bin/env python3
"""Mince pie robot excuse entry: publish the line as entry.txt."""
import os
from pathlib import Path

TEXT = "I ate the last mince pie to protect you from its calories; my guilt module is still buffering."


def main() -> int:
    assert len(TEXT) <= 160
    out = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
