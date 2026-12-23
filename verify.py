"""Run from a local checkout. Only the Python standard library is needed."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
folders = sorted((root / "skills").glob("*/SKILL.md"))
if len(folders) != 7:
    raise ValueError("Expected seven skills")
index = (root / "README.md").read_text(encoding="utf-8")
for spec in folders:
    name = spec.parent.name
    body = spec.read_text(encoding="utf-8")
    if not body.startswith(f"---\nname: {name}\ndescription: ") or "\n---\n\n#" not in body:
        raise ValueError(f"Check the header in {name}")
    if f"(skills/{name}/SKILL.md)" not in index or "(check.py)" not in body:
        raise ValueError(f"Check the links in {name}")
    subprocess.run([sys.executable, "-I", str(spec.with_name("check.py"))], check=True)
