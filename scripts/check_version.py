"""Validate the release identifier against user-facing version labels."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def check():
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("VERSION must be major.minor.patch")
    checks = {
        "README.md": f"Release candidate: v{version}",
        "web/index.html": f"INDEPENDENT PORTFOLIO / V{version}",
        "web/portfolio.html": f"Toolkit v{version}",
        "docs/browser_demo.md": f"Browser demonstration (v{version})",
        "CHANGELOG.md": f"## {version} —",
    }
    for path, label in checks.items():
        if label not in (ROOT / path).read_text(encoding="utf-8"):
            raise ValueError(f"Version mismatch: {path}")
    print(f"Version consistency: {version}")

if __name__ == "__main__":
    check()
