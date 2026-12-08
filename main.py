#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets a real failure mode: agents inventing functions, methods,
or flags that do not exist in the installed library or the repo.
"""
import os


# The entry: one paste-ready system-prompt instruction, under 200 chars.
# It forces the agent to ground every call in real, checkable source code
# instead of trusting its memory of an API that may not exist.
LINE = (
    "Before calling any function, method, or flag, verify it exists in the "
    "installed library or this repo's source; if you cannot find it, say so "
    "instead of inventing it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
