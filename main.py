"""The One-Sentence Dev Horror Story.

Writes one horror story to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
A best-effort copy is also attempted next to this script; the grading
sandbox mounts the repo read-only, so that copy must never fail the run.
"""
import os

ENTRY = "I deployed to production on Friday evening, the database had no backup, and the only person who knew the rollback password was already on a plane."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Best-effort copy inside the repo; never fail the run over it.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass

if __name__ == "__main__":
    main()
