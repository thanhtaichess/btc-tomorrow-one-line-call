import os

ENTRY = (
    "BTC/USD falls to close December 12 at $46,380 as the midnight "
    "federal funding deadline lapses into a government shutdown."
)


def check_gate(text: str) -> None:
    """Self-check the sealed gate before writing; raise instead of writing."""
    text.encode("utf-8", errors="strict")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_gate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
