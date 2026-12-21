"""Grandpa's funniest one-liner, written to /output/entry.txt.

The joke is assembled from its beats so each part can be checked on
its own, then validated as a whole before anything is written.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 200

SETUP = "Finally learned the heart emoji."
ESCALATION = "Sent 47 to the plumber."
PUNCHLINE = "He fixed the sink for free and won't make eye contact anymore."
SIGN_OFF = "- Grandpa"

BEATS = (SETUP, ESCALATION, PUNCHLINE, SIGN_OFF)
LINE = " ".join(BEATS)


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the contract."""
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    return line


def validate_beats(beats: tuple[str, ...]) -> tuple[str, ...]:
    """Each beat must be non-empty, single-line, and already trimmed."""
    for beat in beats:
        if not beat or beat != beat.strip():
            raise ValueError(f"beat is empty or untrimmed: {beat!r}")
        if "\n" in beat or "\r" in beat:
            raise ValueError(f"beat spans multiple lines: {beat!r}")
    return beats


def write_atomically(path: Path, text: str) -> Path:
    """Write via a sibling temp file so readers never see a partial line."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    tmp_path.write_text(text, encoding="utf-8")
    tmp_path.replace(path)
    return path


def emit() -> Path:
    beats = validate_beats(BEATS)
    text = validate(" ".join(beats))
    return write_atomically(OUTPUT_PATH, text + "\n")


def main() -> int:
    written = emit()
    print(f"wrote {len(LINE)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
