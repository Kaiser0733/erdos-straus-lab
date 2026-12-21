"""Run the exact, standard-library-only examples shipped with this archive."""
from pathlib import Path
import subprocess
import sys

checks = Path(__file__).resolve().parent
for script in sorted(checks.glob("*.py")):
    if script.name == Path(__file__).name:
        continue
    print(script.name, flush=True)
    args = [str(checks / "pierpont" / "pierpont.json")] if script.name == "persistent-farey-pierpont-referee.py" else []
    subprocess.run([sys.executable, str(script), *args], check=True, cwd=checks.parent)

print("pierpont/verify_pierpont.py", flush=True)
subprocess.run([sys.executable, str(checks / "pierpont" / "verify_pierpont.py")], check=True, cwd=checks.parent)
for directory, filename in (("pierpont-extra", "verify_pierpont_extra.py"), ("smooth8", "verify_smooth8.py"), ("smooth64", "verify_smooth64.py")):
    print(f"{directory}/{filename}", flush=True)
    subprocess.run([sys.executable, str(checks / directory / filename)], check=True, cwd=checks.parent)
