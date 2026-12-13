import os
from pathlib import Path

LINE = (
    "Yesterday I held a whole salary; today I hold a receipt for $214 sneakers, "
    "a $38 ramen 'treat', and rent's autograph — I'm not empty, I'm a museum of Friday's confidence."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
