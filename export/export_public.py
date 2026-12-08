"""Build this public repo's content from the private print folder.

Usage:
    py -3 export/export_public.py <private print folder>

Copies the files listed in FILES, keeping their folder names (TOOLS, LOG, MD,
CUSTOM, GOO, IMPORTS) so every relative path inside them stays true. Then:

  - replaces the private folder's absolute path with <project root>
  - removes what was paid for the hardware (purchase prices in Equipment Spec)

and refuses to write anything if the result still contains a home path, an
email address, a private IP, a key-shaped string, or a mention of the sealed
design folder. Files not in FILES (models, sliced files, the vendor manual,
the AI install) are never copied.

The generated folders are never edited by hand: change the private folder,
then run this again.
"""
from __future__ import annotations

import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)

FILES = [
    # step contracts
    "CUSTOM/CONTEXT.md", "CUSTOM/README.md", "GOO/CONTEXT.md", "IMPORTS/CONTEXT.md",
    "TOOLS/CONTEXT.md", "LOG/CONTEXT.md",
    # mesh tools
    "TOOLS/align.py", "TOOLS/assemble.py", "TOOLS/checkmesh.py", "TOOLS/dropdebris.py",
    "TOOLS/fixdepth.py", "TOOLS/gridview.py", "TOOLS/headshot.py", "TOOLS/kitbash.py",
    "TOOLS/measure.py", "TOOLS/printprep.py", "TOOLS/profile.py", "TOOLS/proportions.py",
    "TOOLS/render_ref.py", "TOOLS/rendermesh.py", "TOOLS/run3d.py",
    # the print log and its tools
    "LOG/README.md", "LOG/print-log.jsonl", "LOG/analyze.py", "LOG/file_by_outcome.py",
    "LOG/goo_islands.py",
    # docs
    "MD/Resin Print Pipeline - Verified Process.md", "MD/Resin Printing Cheat Sheet.md",
    "MD/Mars 5 Master Guide.md", "MD/Equipment Spec.md", "MD/Software Setup & Links.md",
    "MD/First Session Checklist.md", "MD/Cones of Calibration V3 - Mars 5 Slicing Plan.md",
    "MD/Exposure Test - How to Read.md", "MD/CODEX-PROMPT.md", "MD/Print Log.md",
    "MD/research/local-image-to-3d/report.md",
    "MD/research/local-image-to-3d/notes/deployment_options.md",
    "MD/research/local-image-to-3d/notes/hardware_feasibility_blackwell_16gb.md",
    "MD/research/local-image-to-3d/notes/licensing.md",
    "MD/research/local-image-to-3d/notes/model_landscape_quality.md",
    "MD/research/local-image-to-3d/notes/print_suitability_workflow.md",
]
TOP_DIRS = sorted({f.split("/")[0] for f in FILES})

ROOT_PATH = re.compile(r"C:[\\/]+Users[\\/]+[^\\/\s`'\"]+[\\/]+Desktop[\\/]+3D Printing", re.I)
PRICE_IN_HEADING = re.compile(r"(\((?:open box|new)[^)]*?), \$[0-9][0-9,.]*\)", re.I)

LEAKS = [
    ("home path", re.compile(r"[A-Z]:[\\/]+Users[\\/]+|/home/[a-z]|/Users/[a-z]", re.I)),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}")),
    ("private IP", re.compile(r"\b(10|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}(\.\d{1,3})?\b")),
    ("key", re.compile(r"\b(sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})")),
    ("sealed folder", re.compile(r"goobert", re.I)),
]


def transform(rel: str, text: str) -> str:
    text = ROOT_PATH.sub("<project root>", text)
    if rel == "MD/Equipment Spec.md":
        text = PRICE_IN_HEADING.sub(r"\1)", text)
    return text


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    src = os.path.abspath(argv[0])
    out: dict[str, str] = {}
    problems: list[str] = []
    for rel in FILES:
        path = os.path.join(src, *rel.split("/"))
        if not os.path.exists(path):
            problems.append(f"missing in source: {rel}")
            continue
        with open(path, encoding="utf-8", errors="strict") as fh:
            text = transform(rel, fh.read())
        for name, rx in LEAKS:
            for m in rx.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                problems.append(f"{rel}:{line}: {name}: {m.group(0)[:40]}")
        out[rel] = text
    if problems:
        print("Refusing to write. Fix these in the source (or in transform()):")
        for p in problems:
            print("  " + p)
        return 1

    for top in TOP_DIRS:
        shutil.rmtree(os.path.join(REPO, top), ignore_errors=True)
    for rel, text in out.items():
        dest = os.path.join(REPO, *rel.split("/"))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    print(f"{len(out)} files written into {', '.join(d + '/' for d in TOP_DIRS)}; leak check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
