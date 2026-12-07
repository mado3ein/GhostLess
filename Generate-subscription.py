#!/usr/bin/env python3
"""Build the GHOSTLESS subscription from every JSON config in Configs/."""

from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
CONFIG_DIR = ROOT / "Configs"
OUTPUT_FILE = ROOT / "Subscription" / "GHOSTLESS.json"

def main() -> int:
    files = sorted(CONFIG_DIR.glob("*.json"))
    if not files:
        print("No JSON configuration files found in Configs/.")
        return 1

    configs = []
    for path in files:
        try:
            with path.open("r", encoding="utf-8") as f:
                config = json.load(f)
        except (OSError, json.JSONDecodeError) as exc:
            print(f"ERROR: {path.name}: {exc}")
            return 1
        if not isinstance(config, dict):
            print(f"ERROR: {path.name}: top-level JSON value must be an object.")
            return 1
        configs.append(config)
        print(f"OK  {path.name}")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open("w", encoding="utf-8", newline="\\n") as f:
        json.dump(configs, f, ensure_ascii=False, indent=2)
        f.write("\\n")

    # Read back to verify that the generated subscription is valid JSON.
    with OUTPUT_FILE.open("r", encoding="utf-8") as f:
        check = json.load(f)
    if not isinstance(check, list) or len(check) != len(files):
        print("ERROR: subscription verification failed.")
        return 1

    print(f"\\nCreated: {OUTPUT_FILE.relative_to(ROOT)}")
    print(f"Configurations: {len(configs)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
