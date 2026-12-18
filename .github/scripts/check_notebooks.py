"""Fail if any notebook under content/ is too large, has saved errors,
exposes a local file path in its outputs, or does not print the Python
and package versions it ran with.

Also warn (without failing) when a printed version differs from the one
pinned in requirements.txt, which means the saved outputs are stale.

Uses only the standard library so it runs without installing anything.
Run from the repository root: python .github/scripts/check_notebooks.py
"""

import json
import re
import sys
from pathlib import Path

MAX_MB = 5.0
# Windows user folders, and Linux/macOS home folders that are not part of a URL.
LOCAL_PATH = re.compile(
    r"([A-Za-z]:\\\\[Uu]sers\\\\|(?<![\w.])/home/[a-z0-9_.-]+/|(?<![\w.])/Users/[A-Za-z0-9_.-]+/)"
)
# Lines printed by the version cell, e.g. "Python          3.14.6" or "pandas          3.1.2"
VERSION_LINE = re.compile(r"^(\S+) {2,}(\d\S*)$", re.M)

requirements = Path("requirements.txt").read_text(encoding="utf-8")
PINS = {
    name.lower(): ver
    for name, ver in re.findall(r"^([A-Za-z0-9_.-]+)==(\S+)", requirements, re.M)
}
python_pin = re.search(r"Tested with Python (\d+\.\d+)", requirements)
if python_pin:
    PINS["python"] = python_pin.group(1)

problems = []
warnings = []
for path in sorted(Path("content").rglob("*.ipynb")):
    if ".ipynb_checkpoints" in path.parts:
        continue
    size_mb = path.stat().st_size / 1e6
    if size_mb > MAX_MB:
        problems.append(
            f"{path}: {size_mb:.1f} MB (limit {MAX_MB} MB). "
            "Aggregate data before plotting instead of embedding every row."
        )
    nb = json.loads(path.read_text(encoding="utf-8"))
    printed_versions = {}
    for i, cell in enumerate(nb.get("cells", [])):
        for out in cell.get("outputs", []):
            if out.get("output_type") == "stream":
                text = "".join(out.get("text", []))
                if re.search(r"^Python {2,}\d", text, re.M):
                    printed_versions = dict(VERSION_LINE.findall(text))
            if out.get("output_type") == "error":
                problems.append(
                    f"{path}: cell {i} has a saved error ({out.get('ename')}). "
                    "Fix the cell and re-run the notebook."
                )
            match = LOCAL_PATH.search(json.dumps(out))
            if match:
                problems.append(
                    f"{path}: cell {i} output contains a local path ({match.group(0)}). "
                    "Fix the warning or error that prints it and re-run."
                )
    if not printed_versions:
        problems.append(
            f"{path}: no saved output prints the Python and package versions. "
            "Add the version cell described in AGENTS.md and re-run."
        )
    for name, ver in printed_versions.items():
        pin = PINS.get(name.lower())
        if pin and not (ver == pin or (name == "Python" and ver.startswith(pin + "."))):
            warnings.append(
                f"{path}: outputs were produced with {name} {ver}, "
                f"but requirements.txt pins {pin}. Re-run the notebook."
            )

for w in warnings:
    print(f"Warning: {w}")
if problems:
    print("Notebook check failed:")
    for p in problems:
        print(f"  - {p}")
    sys.exit(1)
print("Notebook check passed.")
