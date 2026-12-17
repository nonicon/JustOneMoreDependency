"""Just One More Dependency.

Writes the single entry line into entry.txt inside the output directory.
Standard library only; no network access.
"""

import os
import shutil

LINE = (
    "Just one more: it removes unused dependencies — it only needs "
    "214 dependencies of its own to decide which ones are unused."
)


def main() -> None:
    """Clear the output directory's contents and write the entry line."""
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
