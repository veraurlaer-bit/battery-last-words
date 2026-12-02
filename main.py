"""Battery last-words entry for make.fun.

Writes the phone battery's final line at 1% to /output/entry.txt.
"""

from pathlib import Path

DYING_LINE = "I kept your 3,000 unsaved photos alive on my last 1%, and the charger was in your bag the whole time. Good—"

DESTINATION = Path("/output/entry.txt")

# The gate wants 1 to 200 characters; the line cuts off mid-word on purpose,
# as if the screen went black before the battery could finish.
assert 1 <= len(DYING_LINE) <= 200


def main() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(DYING_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
