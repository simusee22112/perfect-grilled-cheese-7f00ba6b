import os
from pathlib import Path

ENTRY = (
    "Spread mayo on sourdough, layer Gruyere and sharp cheddar with a pinch of mustard, "
    "dust the outside with parmesan, then cook low and slow 4 minutes per "
    "side until crisp with a lacy cheese frico edge."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
