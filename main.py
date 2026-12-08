#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line to /output/entry.txt: the single funniest line a CAPTCHA
challenge could say to a human proving they are not a robot.

The joke: the CAPTCHA is not a neutral test. It is a suspicious little
gatekeeper with a tiny bit of power, and it uses that power to rig the
test while being fake-polite about it. The sting lands on the human:
you were never going to pass, because the machine moved the goalposts
mid-sentence. The opening sentence is verbatim CAPTCHA-speak, so the
line could only come from a CAPTCHA; the twist is the machine
confessing, mid-test, that it is cheating.
"""

import os

ONE_LINER = (
    "Select all images with a crosswalk. "
    "I moved one while you were reading this. Good luck."
)


def main() -> None:
    text = ONE_LINER.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
