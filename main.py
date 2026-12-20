"""One-line excuse for calling in sick, written to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "I can't come in: at 2:13 a.m. I ate the gas-station sushi "
    "Greg begged me not to buy. Greg was right. I hate that for me."
)

assert 1 <= len(EXCUSE) <= 160, "excuse must fit the 160-character gate"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
