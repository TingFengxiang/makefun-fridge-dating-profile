text = 'Single, emotionally available, owns three mustards and one mystery tub from October; seeks someone who finishes leftovers instead of archiving them.'
import os


def main() -> None:
    """Write the judged one-liner to /output/entry.txt and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
