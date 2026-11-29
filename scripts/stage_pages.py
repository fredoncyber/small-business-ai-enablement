"""Stage only explicitly approved public assets; never copy pilot data."""
import shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ("index.html", "style.css", "core.js", "app.js", "portfolio.html", "portfolio.css")


def stage():
    destination = ROOT / "public"
    if destination.exists():
        raise SystemExit("public already exists; remove it only after reviewing its contents")
    destination.mkdir()
    for asset in ASSETS:
        shutil.copyfile(ROOT / "web" / asset, destination / asset)
    print("Staged", len(ASSETS), "public assets")


if __name__ == "__main__":
    stage()
