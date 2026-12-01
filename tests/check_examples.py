"""Execute the original Python experiments in chapter Markdown."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
count = 0
for path in sorted((root / "chapters").glob("*.md")):
    for code in re.findall(r"^\x60\x60\x60python\s*\n(.*?)^\x60\x60\x60\s*$", path.read_text(encoding="utf-8"), re.M | re.S):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run([sys.executable, "-I", "-c", code], cwd=d, check=True, timeout=15)
        count += 1
        print(path.name, "PASS")
assert count == len(list((root / "chapters").glob("*.md"))), count
print(count, "examples passed")
