import os
from pathlib import Path

LINE = (
    "I saved thesis_final_FINAL2.docx, but the unsaved paragraph "
    "about your ex dies with me — honestly, my finest edit."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
