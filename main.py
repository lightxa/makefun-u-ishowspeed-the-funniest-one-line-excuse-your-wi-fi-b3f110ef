"""Write the router's one-line excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I didn't drop the connection, I staged an intervention: "
    "38 devices, a baby monitor and the neighbour's microwave "
    "were screaming on 2.4GHz, so I blinked orange and played dead."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
