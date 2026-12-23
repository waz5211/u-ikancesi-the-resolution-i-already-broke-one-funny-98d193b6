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
    # Guard the competition's length limit before writing anything, so a
    # future edit that overruns it fails loudly instead of scoring zero.
    assert 0 < len(LINE) <= 160, f"line is {len(LINE)} chars, limit is 160"
    text = LINE + "\n"
    # Prefer /output when it exists or can be created; if that directory
    # is not writable (local runs, sandboxes), fall back to the cwd so
    # the entry is still produced somewhere inspectable.
    for directory in ("/output", "."):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the current directory")


if __name__ == "__main__":
    main()
