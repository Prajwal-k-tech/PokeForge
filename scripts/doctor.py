"""Report prerequisites for the historical local baseline smoke runs."""
from pathlib import Path
import hashlib
import shutil
import subprocess
from bootstrap_sources import SOURCES

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    missing = False
    for name in ("git", "node", "cargo"):
        location = shutil.which(name)
        print(f"{name}: {location or 'MISSING; install and add to PATH'}")
        missing |= location is None
    for name, _url, expected in SOURCES:
        checkout = ROOT / ".external" / name
        try:
            head = subprocess.check_output(
                ["git", "-C", str(checkout), "rev-parse", "HEAD"],
                text=True, stderr=subprocess.DEVNULL,
            ).strip()
        except (OSError, subprocess.CalledProcessError):
            head = None
        print(f"{name}: {head or 'MISSING'} (required {expected})")
        missing |= head != expected
    team = ROOT / "data/teams/smoke/pokeforge_smoke.gen9ou_team"
    if team.is_file():
        print(f"Smoke team SHA-256: {hashlib.sha256(team.read_bytes()).hexdigest()}; validate legality and provenance before use")
    else:
        print(f"Smoke team: MISSING at {team}; supply a licensed team and validate gen9ou legality")
        missing = True
    print("NOT READY: agent environments, inference data and checkpoint hashes have not been checked. See docs/status/M0_BASELINE_REPRODUCTION.md.")
    # Never report readiness while the checks required to run agents are absent.
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
