#!/usr/bin/env python3
"""One-sentence verdict on agents vs humans."""

LINE = (
    "Agents recall a million lines and ship before coffee cools; "
    "humans know which line to delete, taste the risk, and sign the blame."
)


def main() -> None:
    import os
    from pathlib import Path

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
