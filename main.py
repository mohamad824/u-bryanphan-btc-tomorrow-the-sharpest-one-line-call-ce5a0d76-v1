import os

CALL = (
    "BTC closes Sunday, 13 Dec 2026, at $48,640: the $47,266 double bottom "
    "turns extreme-fear shorts into fuel for a thin-liquidity squeeze."
)


def main() -> None:
    directory = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as stream:
        stream.write(CALL)


if __name__ == "__main__":
    main()
