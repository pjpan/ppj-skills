from pathlib import Path

home = Path.home()
root = Path(__file__).resolve().parent.parent

source = (
    root / "config/workflow-instructions.md"
).read_text(encoding="utf-8")

start = "<!-- PPJ-WORKFLOW-START -->"
end = "<!-- PPJ-WORKFLOW-END -->"

targets = [
    home / ".claude/CLAUDE.md",
    home / ".codex/AGENTS.md",
]

block = f"{start}\n{source.strip()}\n{end}"

for path in targets:
    path.parent.mkdir(parents=True, exist_ok=True)

    old = path.read_text(
        encoding="utf-8"
    ) if path.exists() else ""

    if start in old and end in old:
        left, remainder = old.split(start, 1)
        _, right = remainder.split(end, 1)
        new = left + block + right

    elif start in old or end in old:
        print(f"[SKIP] Incomplete managed block: {path}")
        continue

    else:
        new = old.rstrip() + "\n\n" + block + "\n"

    if new != old:
        if path.exists():
            backup = path.with_name(
                path.name + ".ppj-backup"
            )
            if not backup.exists():
                backup.write_text(old, encoding="utf-8")

        path.write_text(new, encoding="utf-8")

    print(f"[OK] {path}")

print("For ZCode and WorkBuddy, import the shared instructions")
print("into their verified global instruction settings.")
