# A tired wallet files its one-star review of the human who keeps it empty.
import os
import stat

REVIEW = "★☆☆☆☆ 1 star: he crams me with lint, three maxed cards, and 2:47 a.m. checkout sprees, then asks why I'm empty — sir, I watched you do this to both of us."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
