# A tired wallet files its one-star review of the human who keeps it empty.
import os
import tempfile

REVIEW = "★☆☆☆☆ 1 star: he crams me with lint, three maxed cards, and 2:47 a.m. checkout sprees, then asks why I'm empty — sir, I watched you do this to both of us."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(REVIEW + "\n")
        os.replace(tmp_path, entry_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
