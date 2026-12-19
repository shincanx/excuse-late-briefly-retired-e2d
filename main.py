"""Briefly Retired — a one-line excuse for being late to work."""

import os

TEXT = "Sorry I'm late — I sat on the bed to put on my socks, and briefly retired."


def write_entry(output_dir: str) -> str:
    """Write the excuse to entry.txt inside output_dir and return its path."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return entry_path


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
