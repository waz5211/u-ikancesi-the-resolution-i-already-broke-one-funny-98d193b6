"""Write one funny line about a New Year's resolution already broken.

Craft: the setup promises a sensible fix for doomscrolling in bed, then
the confession reveals the writer kept the habit and only changed posture.
The escalation is visual and specific -- standing up at 2 a.m. -- and the
line lands on "lighthouse," an unexpected final image that turns a glowing
phone in the dark into a haunted beacon. It stays relatable because the
failure is not abandoning the resolution outright, but obeying its letter
while gleefully violating its spirit.
"""

import os

LINE = (
    "I resolved to stop doomscrolling in bed, so now I do it standing up "
    "at 2 a.m. like a haunted lighthouse."
)


def main() -> None:
    """Write the line to /output/entry.txt, or ./entry.txt as a fallback."""
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
