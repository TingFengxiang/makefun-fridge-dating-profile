"""One-line entry: the fridge writes a dating profile.

Writes the judged line to /output/entry.txt.
"""
import os

PROFILE = (
    "Single, emotionally available, owns three mustards and one mystery "
    "tub from October; seeks someone who finishes leftovers instead of "
    "archiving them."
)


def emit_entry() -> None:
    """Write PROFILE to the judged sink and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(PROFILE + "\n")
    print(PROFILE)


if __name__ == "__main__":
    emit_entry()
