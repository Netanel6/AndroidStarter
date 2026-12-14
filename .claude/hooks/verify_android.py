"""Run Android checks at Stop when the worktree has pending build inputs."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUTS = (
    "app/src", "app/proguard-rules.pro", "*.gradle", "*.gradle.kts",
    "gradle.properties", "gradle", "gradlew", "gradlew.bat",
)
TASKS = (":app:testDebugUnitTest", ":app:assembleDebug", ":app:lintDebug")


def main():
    if json.load(sys.stdin).get("stop_hook_active"):
        return 0

    status = subprocess.run(
        ["git", "status", "--porcelain=v1", "--untracked-files=all", "--", *INPUTS],
        cwd=ROOT, stdout=subprocess.PIPE, check=True,
    )
    if not status.stdout:
        return 0

    with tempfile.TemporaryFile() as log:
        result = subprocess.run(
            ["./gradlew", "--console=plain", *TASKS], cwd=ROOT,
            stdout=log, stderr=subprocess.STDOUT,
        )
        if result.returncode:
            log.seek(max(0, log.tell() - 6000))
            print(log.read().decode(errors="replace"), file=sys.stderr)
            print("Android verification failed. Fix the issue and rerun "
                  + " ".join(("./gradlew", *TASKS))
                  + ", or report the blocker.", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Android verification could not run: {error}", file=sys.stderr)
        sys.exit(2)
