"""Replay exact finite checks from this folder; requires Python 3.10+ and C++17."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Run with Python assertions enabled.")
for name in ("triangle_scaffold.py", "erasure_two.py", "erasure_delta.py", "switch_controls.py"):
    print(name, flush=True)
    subprocess.run([sys.executable, "-I", str(root/name)], cwd=root, check=True)
with tempfile.TemporaryDirectory() as build_dir:
    binary = Path(build_dir)/"erasure_three"
    print("erasure_three.cpp (C++17)", flush=True)
    subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O2",str(root/"erasure_three.cpp"),"-o",str(binary)], check=True)
    subprocess.run([str(binary)], check=True)
print("All finite checks passed.")
