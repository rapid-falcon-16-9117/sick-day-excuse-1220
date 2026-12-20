"""Sick-day excuse entry: emits one line for the judges to compare."""

import os
from pathlib import Path

EXCUSE = (
    "Tell Greg I'm sick with a 101.8 fever \u2014 he faked 5 funerals "
    "this year, so he can cover one real illness without delivering "
    "the eulogy."
)


def output_folder() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def check_length(text: str, cap: int = 160) -> None:
    """Guard the competition cap before anything is written out."""
    if not 1 <= len(text) <= cap:
        raise ValueError(f"excuse is {len(text)} chars, cap is {cap}")
    if "\n" in text:
        raise ValueError("excuse must stay on a single line")


def main() -> None:
    check_length(EXCUSE)
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
