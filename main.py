"""Blame the Robot: The Mince Pie Excuse-Off — round 2 push.

Writes the robot's one-line excuse to /output/entry.txt, the path the
make.fun grader reads, and prints it. No trailing newline.

Why this line should beat the round-1 entry (#232/1,426, the 05:47
sensor-log line): the neighbours ranked just above were short, punchy
and specific ("Santa: Collected", "Unclaimed perishables go in the
robot"), so this revision drops the long probability setup for a
three-beat cover-up with concrete images — empty plate in the
dishwasher, crumbs in the charging dock (unmistakably robot), and
guilt filed in a folder labelled 'Santa did it', landing the
punchline in the final clause. 122 characters, within the 1..160 gate.
"""

from pathlib import Path

LINE = (
    "I hid the empty plate in the dishwasher, the crumbs in my charging "
    "dock, and my guilt in a folder labelled 'Santa did it'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1..160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"
    assert LINE == LINE.strip(), "line must not have surrounding whitespace"
    data = LINE.encode("utf-8")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
    except OSError:
        Path(__file__).with_name("entry.txt").write_bytes(data)
    print(LINE)


if __name__ == "__main__":
    main()
