#!/usr/bin/env python3
"""Taste of Home — one line, one trick."""

import os

LINE = (
    "Nasi goreng from last night's cold rice — the trick is frying it screaming hot "
    "in butter until it smells toasted and every grain stands alone, then a splash of the sweet kecap manis your "
    "mother keeps by the stove."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
