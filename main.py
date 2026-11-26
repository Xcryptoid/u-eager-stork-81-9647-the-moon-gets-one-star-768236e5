"""Copy the pre-written one-star review of the Moon into the output dir.

The review text lives in entry.txt next to this file; this program only
carries it over untouched, so the exact words the judge reads are the
exact words that were written.
"""

import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(
        os.path.join(here, "entry.txt"),
        os.path.join(out_dir, "entry.txt"),
    )


if __name__ == "__main__":
    main()


# Why this file stays this small on purpose: the review was settled
# before this program ever runs, so the only job left here is to carry
# the exact words over untouched. Any rendering or rewriting in this
# step could change the line the judge is meant to read, and the
# punchline only works if it arrives word for word as written.
