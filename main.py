"""Write one line: the funniest excuse for wearing pajamas all day.

Revision note: the first draft explained the joke ("changing felt like
lying about productivity"). This version stages it instead — the pajamas
get a voice, the calendar supplies the evidence, and "Sit down" lands
as the punchline. Shorter, more human, and the excuse stays on-subject.
"""

import os

LINE = (
    "I tried to put on real clothes, but my pajamas staged an "
    "intervention: 'We've seen your calendar. Sit down.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
