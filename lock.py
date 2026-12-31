"""Lock the exact versions of every installed package into requirements.txt.

Running `python lock.py` in the same environment always rewrites the same
file, so `git diff requirements.txt` stays empty unless the environment
actually changes (dependency drift). The locally developed project itself
is excluded: it is installed editable and reinstalled from source.
"""
import subprocess
import sys

LOCAL_PROJECTS = {"gradebook-service"}


def main() -> None:
    frozen = subprocess.check_output(
        [sys.executable, "-m", "pip", "freeze"], text=True
    )
    lines = []
    for line in frozen.splitlines():
        line = line.strip()
        if not line or line.startswith("-e ") or line.startswith("#"):
            continue
        name = line.split(" @ ", 1)[0].split("==", 1)[0].strip().lower()
        if name in LOCAL_PROJECTS:
            continue
        lines.append(line)
    lines.sort(key=str.lower)
    with open("requirements.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
