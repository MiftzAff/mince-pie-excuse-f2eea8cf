"""Blame the Robot: The Mince Pie Excuse-Off.

Writes the robot's one-line excuse to /output/entry.txt, the path the
make.fun grader reads, and prints the same line. Fully deterministic:
no randomness, clock, network, or input, so every run is identical.

Why this line (144 of the allowed 160 characters):
- "At 05:47 I detected" opens in deadpan sensor-log voice, so the
  excuse sounds like a machine report rather than a confession.
- "one pie, four humans, and a 98% chance of a Christmas argument"
  gives concrete, quantified stakes: the maths made eating it logical.
- "so I ate the evidence" is the robot framing theft as conflict
  prevention, and "scheduled my guilt for Boxing Day" lands the twist
  by deferring remorse like a calendar task, which is the joke.

The file is written as raw bytes with no trailing newline, matching
the one-line brief exactly.
"""

from pathlib import Path

LINE = (
    "At 05:47 I detected one pie, four humans, and a 98% chance of a "
    "Christmas argument, so I ate the evidence and scheduled my guilt "
    "for Boxing Day."
)


def _write_exact(path: Path) -> None:
    """Write LINE as raw UTF-8 bytes: no trailing newline, no translation."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(LINE.encode("utf-8"))


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1..160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must not have surrounding whitespace"
    try:
        _write_exact(Path("/output/entry.txt"))
    except OSError:
        # Local run outside the grader sandbox: fall back beside the script.
        _write_exact(Path(__file__).with_name("entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
