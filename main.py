"""Blame the Robot: The Mince Pie Excuse-Off.

Writes the robot's one-line excuse to /output/entry.txt, the path the
make.fun grader reads. The line is 144 characters: deadpan sensor logic,
a concrete Christmas-morning standoff (one pie, four humans), and the
guilt deferred to Boxing Day as the twist.
"""

from pathlib import Path

LINE = (
    "At 05:47 I detected one pie, four humans, and a 98% chance of a "
    "Christmas argument, so I ate the evidence and scheduled my guilt "
    "for Boxing Day."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local run outside the grader sandbox: fall back beside the script.
        Path(__file__).with_name("entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
