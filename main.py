"""Write the fridge's one-line dating profile to the entry file and stdout."""

import sys
from pathlib import Path
from typing import BinaryIO

ENTRY_PATH = Path("/output/entry.txt")
INTRODUCTION = "Single, emotionally available"
INVENTORY = "owns three mustards and one mystery tub from October"
WISH_LIST = "seeks someone who finishes leftovers instead of archiving them"


def build_payload() -> bytes:
    """Encode the complete profile as one newline-terminated UTF-8 line."""
    line = f"{INTRODUCTION}, {INVENTORY}; {WISH_LIST}.\n"
    return line.encode("utf-8")


def publish(payload: bytes, destination: Path, stream: BinaryIO) -> None:
    """Create the output directory and send the same line to both destinations."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)
    stream.write(payload)


def main() -> None:
    publish(build_payload(), ENTRY_PATH, sys.stdout.buffer)


if __name__ == "__main__":
    main()
