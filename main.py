"""Blame the Robot: The Mince Pie Excuse-Off
Writes the entry text to /output/entry.txt (gate: 1-160 chars; this entry: 123)."""
import os
ENTRY = "I ate the last mince pie to prevent a Christmas-morning custody battle. You're welcome. My remorse installs after presents."

def main():
    out = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"; os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
