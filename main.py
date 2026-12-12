import os

ENTRY = (
    "At 1%, fan screaming, screen strobing over 47 tabs: tell your "
    "coworkers their 'gaming laptop' just rage-quit first."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(os.path.join(out, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
