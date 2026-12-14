"""Write one short excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late: a pigeon wandered into my stairwell, "
    "we both panicked politely for ten minutes, "
    "and it found the exit before me."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
