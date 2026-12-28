#!/usr/bin/env python3
"""Reproduce frozen INITIAL/P39 figures without running simulations."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
JOBS = {
    "standard": ("decode8k_20strategies", "generate_plots.py"),
    "axes": ("decode8k_20strategies", "adjust_axes.py"),
    "grouped": ("decode8k_20strategies", "grouped_before_after/generate.py"),
    "three": ("tp8_dcp_three_curves", "generate_curves.py"),
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--view", choices=["all", *JOBS], default="all")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs",
                        help="New output directory; must not already exist")
    args = parser.parse_args()
    for entry in json.loads((ROOT / "SOURCE_MANIFEST.json").read_text()):
        path = ROOT / entry["file"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
            parser.error(f"Bundled source/evidence hash mismatch: {path}")
    out = args.output_dir.expanduser().resolve()
    if out.exists():
        parser.error(f"Output already exists; select a new --output-dir: {out}")
    out.mkdir(parents=True)
    selected = list(JOBS) if args.view == "all" else [args.view]
    for group in dict.fromkeys(JOBS[job][0] for job in selected):
        shutil.copytree(ROOT / "bundled" / group, out / group)
    env = dict(os.environ, MPLCONFIGDIR=str(out / ".mplconfig"))
    for job in selected:
        group, script = JOBS[job]
        path = out / group / script
        print(f"Rendering {job}: {path}", flush=True)
        subprocess.run([sys.executable, str(path)], cwd=path.parent, env=env, check=True)
    images = sorted(str(p.relative_to(out)) for p in out.rglob("*.png"))
    report = {"views": selected, "png_count": len(images), "images": images,
              "new_simulations": 0, "data_version": "20261106 INITIAL/P39"}
    (out / "render_manifest.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"Finished: {len(images)} PNG figures plus PDFs in {out}")

if __name__ == "__main__":
    main()
