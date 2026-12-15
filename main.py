"""The Typo Was Load-Bearing.

One-line entry for the make.fun bounty "Quick Fix, Three Days
Later". The program writes the single entry line to
/output/entry.txt, as the bounty rules require.
"""

from pathlib import Path

LINE = (
    "Great news, day 3: the quick fix is done — I fixed one typo "
    "for 40,000 users, but the typo was load-bearing, so the app "
    "now has a new foundation, roof, and address."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
