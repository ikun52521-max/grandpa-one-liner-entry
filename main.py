"""Grandpa's funniest one-liner, written to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Finally learned the heart emoji. Sent 47 to the plumber. "
    "He fixed the sink for free and won't make eye contact anymore. - Grandpa"
)


def emit() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("line must be one line of 1-200 characters")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
