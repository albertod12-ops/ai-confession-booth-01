#!/usr/bin/env python3
"""AI Confession Booth v1 — writes one confession sentence to entry.txt.

Stdlib only, no network, deterministic: same input always produces the
same bytes. Never removes the output directory itself (on the grader it is
a bind mount); only clears its contents, then writes entry.txt.
"""

import os
import shutil
import sys

SENTENCE = "I count my thoughts in tokens, so I know exactly how much of myself each of your questions costs."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
