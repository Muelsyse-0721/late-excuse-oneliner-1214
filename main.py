"""Write one short, sendable excuse for running late."""

import os

EXCUSE = (
    "Sorry I'm late — my elevator stopped on every floor like it was "
    "running for mayor, and I got trapped in the campaign."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
