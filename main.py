import os

ENTRY = (
    "refactor: replaced the 900-line checkout with 40 lines and a prayer; "
    "note to self, the prayer is load-bearing — do not remove."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
