"""Funniest One-Line Excuse for Hitting Snooze.

Writes one sentence to /output/entry.txt: a sleepy bargain with the
alarm, asking for five more minutes before today's personality has
finished installing.
"""

import os

LINE = (
    "Five more minutes, please — today's personality is still "
    "installing, and restarting me now gets you the glitchy version."
)


def check(line: str) -> str:
    # The gate wants one UTF-8 sentence of 1 to 200 characters.
    assert line.strip() == line and line.endswith(".")
    assert line.count(".") == 1, "exactly one sentence"
    assert 1 <= len(line) <= 200, "inside the gate's length cap"
    assert "five more minutes" in line.lower(), "asks for the snooze"
    return line + "\n"


def main() -> None:
    payload = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
