"""Lint every Google Vids script in videos/ with graphe:vids' own lint, from a techne checkout.

Usage: python3 videos/check_script.py [script.md ...]   (default: every videos/*/script.md)

The lint and its rules live in techne (plugins/graphe/skills/vids/scripts/check_script.py,
rules in its references/vids-rules.md), so this repo keeps no copy that could drift. VIDS_CHECK
names the script; otherwise CI's pinned checkout at .deps/techne-vids, then a techne checkout
beside this repo, or beside the main checkout when run from a worktree.
"""

import importlib.util
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
REL = pathlib.Path("plugins/graphe/skills/vids/scripts/check_script.py")
CANDIDATES = [
    *([pathlib.Path(os.environ["VIDS_CHECK"])] if os.environ.get("VIDS_CHECK") else []),
    ROOT / ".deps" / "techne-vids" / REL,
    ROOT.parent / "techne" / REL,
    ROOT.parents[3] / "techne" / REL if len(ROOT.parents) > 3 else ROOT / REL,
]


def _load():
    for path in CANDIDATES:
        if path.is_file():
            spec = importlib.util.spec_from_file_location("graphe_vids_check_script", path)
            assert spec and spec.loader
            module = importlib.util.module_from_spec(spec)
            sys.modules[spec.name] = module  # a dataclass looks its module up here
            spec.loader.exec_module(module)
            return module
    tried = "\n  ".join(str(p) for p in CANDIDATES)
    sys.exit(f"no graphe:vids check_script.py found; set VIDS_CHECK or clone techne. Tried:\n  {tried}")


_lint = _load()
check = _lint.check
spoken_seconds = _lint.spoken_seconds
WORDS_PER_MINUTE = _lint.WORDS_PER_MINUTE
MAX_SECONDS = _lint.MAX_SECONDS


def main(argv: list[str]) -> int:
    """The lint over ARGV, or over every videos/*/script.md when ARGV is empty."""
    if argv:
        return _lint.main(argv)
    scripts = sorted(str(p) for p in HERE.glob("*/script.md"))
    if not scripts:
        print("no scripts found", file=sys.stderr)
        return 1
    return _lint.main(scripts)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
