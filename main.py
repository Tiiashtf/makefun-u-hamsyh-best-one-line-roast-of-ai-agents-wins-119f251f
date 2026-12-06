#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is written fresh in this session, one sentence, well under
the 160-character gate. It roasts the hype itself: the "fully
autonomous" agent that still needs a human to approve its plan to ask
for approval.
"""

import os
import sys

LINE = "Your 'fully autonomous' AI agent just asked me to approve its plan to ask me for approval."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    if not 1 <= len(data) <= 160:
        print(f"entry length {len(data)} out of gate (1-160)", file=sys.stderr)
        return 1
    with open(path, "wb") as f:
        f.write(data)
    # Read back and verify byte for byte.
    with open(path, "rb") as f:
        if f.read() != data:
            print("read-back mismatch", file=sys.stderr)
            return 1
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
