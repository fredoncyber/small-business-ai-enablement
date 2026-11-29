"""Create a reproducible archive of approved blank workshop source materials."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import hashlib
ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "LICENSE", "VERSION", "workshop/README.md", "workshop/facilitator_guide.md",
    "workshop/slides.md", "workshop/participant_workbook.md", "workshop/exercise_key.md",
    "workshop/evaluation.md", "docs/browser_demo.md", "docs/community_pilot_plan.md",
    "docs/evaluation_methodology.md", "docs/pilot_analysis.md", "docs/pilot_protocol.md",
    "templates/community_pilot_trials.csv", "templates/community_case_study.md",
    "templates/pilot_handover.md", "templates/pilot_quality_scorecard.md",
    "examples/synthetic_community_trials.csv", "src/pilot_analysis.py",
    "docs/release_acceptance.md", "docs/release_validation.md", "docs/public_demo_setup.md",
    "scripts/package_workshop.py",
    "web/index.html", "web/style.css", "web/core.js", "web/app.js",
    "web/portfolio.html", "web/portfolio.css",
)

def build(destination):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(destination, "w") as archive:
        for name in FILES:
            path = ROOT / name
            if path.is_symlink() or not path.is_file():
                raise ValueError(f"Invalid package input: {name}")
            info = ZipInfo(name, date_time=(2020, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix(destination.suffix + ".sha256").write_text(
        f"{digest}  {destination.name}\n", encoding="utf-8")
    return digest

if __name__ == "__main__":
    version = (ROOT / "VERSION").read_text().strip()
    print(build(ROOT / "dist" / f"workshop-source-v{version}.zip"))
