"""Fetch pinned source checkouts without replacing an existing directory."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCES = (
    ("showdown", "https://github.com/smogon/pokemon-showdown.git", "a5df8274e85b0889bf2a9b3422a08b39732374fc"),
    ("foul-play", "https://github.com/pmariglia/foul-play.git", "6c467c081e862fb321adb405355beb41aba8e226"),
    ("metamon", "https://github.com/UT-Austin-RPL/metamon.git", "0a00a759c9a4382a2877088d828302ec294a05a5"),
)


def main() -> int:
    base = ROOT / ".external"
    base.mkdir(exist_ok=True)
    for name, url, revision in SOURCES:
        dest = base / name
        if dest.exists():
            try:
                head = subprocess.check_output(["git", "-C", str(dest), "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL).strip()
                dirty = subprocess.check_output(["git", "-C", str(dest), "status", "--porcelain"], text=True)
                origin = subprocess.check_output(["git", "-C", str(dest), "remote", "get-url", "origin"], text=True).strip()
            except (OSError, subprocess.CalledProcessError):
                print(f"Cannot verify {dest}; inspect it before retrying.", file=sys.stderr)
                return 1
            if head != revision or dirty or origin != url:
                print(f"Refusing to modify {dest}: revision, origin or working tree differs.", file=sys.stderr)
                return 1
            print(f"Verified existing {name} at {head}")
            continue
        print(f"Fetching {name} at {revision}", flush=True)
        subprocess.run(["git", "clone", "--no-checkout", url, str(dest)], check=True)
        subprocess.run(["git", "-C", str(dest), "checkout", "--detach", revision], check=True)
        head = subprocess.check_output(["git", "-C", str(dest), "rev-parse", "HEAD"], text=True).strip()
        if head != revision:
            raise RuntimeError(f"{name}: expected {revision}, got {head}")
    print("Sources fetched. Environments, assets and a legal team still require setup; see docs/status/M0_BASELINE_REPRODUCTION.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
