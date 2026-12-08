"""Write the single-line bounty entry to the requested output directory.
The concise prediction was chosen for its bold, checkable crypto–AI claim.
"""

import os
from pathlib import Path


LINE = "By 2027, AI agents will sign most on-chain transactions."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 200:
    raise ValueError("The entry line must be at most 200 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
