"""Report prerequisites for the historical local baseline smoke runs."""
from pathlib import Path
import hashlib
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SHOWDOWN_REV = "a5df8274e85b0889bf2a9b3422a08b39732374fc"


def main() -> int:
    missing = False
    for name in ("git", "node", "cargo"):
        location = shutil.which(name)
        print(f"{name}: {location or 'MISSING; install and add to PATH'}")
        missing |= location is None
    checkout = ROOT / "pokemon-showdown"
    try:
        head = subprocess.check_output(
            ["git", "-C", str(checkout), "rev-parse", "HEAD"],
            text=True, stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        head = None
    print(f"Showdown: {head or 'MISSING'} (required {SHOWDOWN_REV})")
    missing |= head != SHOWDOWN_REV
    team = ROOT / "data/teams/smoke/pokeforge_smoke.gen9ou_team"
    if team.is_file():
        print(f"Smoke team SHA-256: {hashlib.sha256(team.read_bytes()).hexdigest()}; validate legality and provenance before use")
    else:
        print(f"Smoke team: MISSING at {team}; supply a licensed team and validate gen9ou legality")
        missing = True
    print("Agent environments, inference data and checkpoint hashes require separate verification; see docs/status/M0_BASELINE_REPRODUCTION.md.")
    return int(missing)


if __name__ == "__main__":
    raise SystemExit(main())
