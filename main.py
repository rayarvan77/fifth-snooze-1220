"""The alarm clock texts back after the fifth snooze."""

import os

TEXT = (
    "Fifth snooze. Bold. Your 9 a.m. meeting just texted me asking if "
    "you're a rumor, and I told it to check the blanket."
)


def buzz():
    # The clock has seen the blanket fort. It has notes.
    line = TEXT.strip()
    assert 0 < len(line) < 140
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    buzz()
