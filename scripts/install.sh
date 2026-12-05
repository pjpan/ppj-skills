#!/usr/bin/env bash

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"

TARGETS=(
    "$HOME/.agents/skills"
    "$HOME/.claude/skills"
    "$HOME/.zcode/skills"
    "$HOME/.workbuddy/skills"
    "$HOME/.codebuddy/skills"
)

if [[ "${1:-}" == "--update" ]]; then
    git -C "$ROOT" pull --ff-only
fi

python3 - "$ROOT" "${TARGETS[@]}" <<'PY'
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
targets = [Path(p) for p in sys.argv[2:]]

skills = {}

for path in sorted(root.rglob("SKILL.md")):
    relative = path.relative_to(root)

    if any(part.startswith(".") for part in relative.parts):
        continue

    skill = path.parent
    name = skill.name

    if name in skills:
        raise RuntimeError(
            f"Duplicate skill name: {name}\n"
            f"{skills[name]}\n{skill}"
        )

    skills[name] = skill.resolve()

print(f"\nDiscovered {len(skills)} Skills\n")

conflicts = []
summary = {}

for target in targets:
    target.mkdir(parents=True, exist_ok=True)

    print(f"\n========== {target} ==========")

    linked = 0
    unchanged = 0

    for name, source in skills.items():
        dest = target / name

        if dest.is_symlink():
            old = dest.resolve()

            if old == source:
                unchanged += 1
                print(f"[OK] {name}")
                continue

            # Replace only links pointing into this repository.
            if root in old.parents:
                dest.unlink()
            else:
                conflicts.append(str(dest))
                print(f"[CONFLICT] {dest} -> {old}")
                continue

        elif dest.exists():
            try:
                if dest.samefile(source):
                    unchanged += 1
                    print(f"[OK] {name}")
                    continue
            except OSError:
                pass

            conflicts.append(str(dest))
            print(f"[CONFLICT] Existing path: {dest}")
            continue

        dest.symlink_to(source, target_is_directory=True)
        linked += 1

        print(f"[LINK] {name} -> {source}")

    verified = sum(
        (target / name / "SKILL.md").is_file()
        and (target / name).resolve() == source
        for name, source in skills.items()
    )

    summary[str(target)] = {
        "linked": linked,
        "unchanged": unchanged,
        "verified": verified,
    }

print("\n========== SUMMARY ==========")
print(f"Repository: {root}")
print(f"Skills: {len(skills)}")

for target, result in summary.items():
    print(
        f"{target}: "
        f"{result['verified']}/{len(skills)} verified, "
        f"{result['linked']} new, "
        f"{result['unchanged']} unchanged"
    )

if conflicts:
    print("\n========== CONFLICTS ==========")
    for conflict in conflicts:
        print(conflict)
    print("Existing Skills were preserved.")

if conflicts or any(
    result["verified"] != len(skills)
    for result in summary.values()
):
    sys.exit(1)

print("\nAll configured filesystem targets verified.")
print("Restart Agents and verify runtime discovery separately.")
PY
