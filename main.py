"""Friday 5 PM hotfix: one sharp commit subject line.

Writes a single line to /output/entry.txt: a real commit subject for a
Friday 5 PM production hotfix. It names what broke (the Friday deploy
took checkout down) and that it is fixed, with the wit drawn from the
hour itself -- the fix lands before the weekend.
"""

import os

ENTRY = "fix: roll back Friday 5pm deploy that took checkout down, payments restored before the weekend"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
