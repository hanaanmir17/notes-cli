"""A simple command-line notes manager. Each note is a markdown file with a title and timestamp."""
import sys
import re
from datetime import datetime
from pathlib import Path

NOTES_DIR = Path("notes")


def slugify(text):
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "note"


def new_note(title):
    NOTES_DIR.mkdir(exist_ok=True)
    slug = slugify(title)
    path = NOTES_DIR / f"{slug}.md"
    if path.exists():
        path = NOTES_DIR / f"{slug}-{int(datetime.now().timestamp())}.md"
    path.write_text(f"# {title}\n\n_Created: {datetime.now().isoformat(timespec='seconds')}_\n\n")
    print(f"Created: {path}")


def list_notes():
    if not NOTES_DIR.exists() or not any(NOTES_DIR.glob("*.md")):
        print("No notes yet. Add one with: python notes.py new \"Title\"")
        return
    for path in sorted(NOTES_DIR.glob("*.md")):
        lines = path.read_text().splitlines()
        title = lines[0] if lines else "(empty)"
        if title.startswith("# "):
            title = title[2:]
        print(f"{path.stem:<30} {title}")


def search_notes(query):
    if not NOTES_DIR.exists():
        print("No notes yet.")
        return
    query = query.lower()
    found = False
    for path in sorted(NOTES_DIR.glob("*.md")):
        text = path.read_text()
        if query in text.lower():
            found = True
            print(f"--- {path.name} ---")
            for line in text.splitlines():
                if query in line.lower():
                    print(f"  {line.strip()}")
    if not found:
        print(f"No notes matching '{query}'")


def edit_note(slug, text):
    path = NOTES_DIR / f"{slug}.md"
    if not path.exists():
        print(f"No such note: {slug}")
        return
    with path.open("a") as f:
        f.write(f"\n{text}\n")
    print(f"Appended to {path}")


def main():
    if len(sys.argv) < 2:
        list_notes()
        return

    command = sys.argv[1]
    if command == "new" and len(sys.argv) > 2:
        new_note(" ".join(sys.argv[2:]))
    elif command == "list":
        list_notes()
    elif command == "search" and len(sys.argv) > 2:
        search_notes(" ".join(sys.argv[2:]))
    elif command == "edit" and len(sys.argv) > 3:
        edit_note(sys.argv[2], " ".join(sys.argv[3:]))
    else:
        print("Usage: python notes.py [new \"Title\" | list | search TERM | edit SLUG \"text\"]")


if __name__ == "__main__":
    main()
