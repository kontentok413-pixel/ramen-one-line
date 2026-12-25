"""Generate the one-line ramen recipe entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "Scorch 2 tbsp soy sauce in a smoking pan, steep 2 cups chicken stock, "
    "ginger, and kombu 10 min, ladle over 1 tbsp mirin-sesame tare and wavy "
    "ramen boiled 2 min, top with pork, 6-min egg, and nori."
)


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("Entry must not be empty or whitespace.")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line.")
    if len(ENTRY) > 200:
        raise ValueError(f"Entry exceeds 200 characters ({len(ENTRY)}).")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
