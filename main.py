"""Write the one-line gold-versus-Bitcoin entry to /output/entry.txt."""

import os

ENTRY = (
    "Gold for one year: central banks buy through panics while Bitcoin "
    "needs loose liquidity; I trade upside for a steadier store of value."
)


def main() -> None:
    assert ENTRY.isascii() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) + 1 <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
