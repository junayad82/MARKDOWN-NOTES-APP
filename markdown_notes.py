from pathlib import Path
from datetime import datetime

NOTES_FOLDER = Path(__file__).resolve().parent / "notes"


def create_note():
    title = input("Enter note title: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    content = input("Enter your note: ").strip()

    if not content:
        print("Note cannot be empty.")
        return

    NOTES_FOLDER.mkdir(exist_ok=True)

    safe_title = "".join(
        character for character in title
        if character.isalnum() or character in (" ", "-", "_")
    ).strip()

    if not safe_title:
        print("Please use a title with letters or numbers.")
        return

    file_path = NOTES_FOLDER / f"{safe_title}.md"

    if file_path.exists():
        print("A note with that title already exists.")
        return

    note_text = (
        f"# {title}\n\n"
        f"Created: {datetime.now():%Y-%m-%d %H:%M}\n\n"
        f"{content}\n"
    )

    try:
        file_path.write_text(note_text, encoding="utf-8")
        print(f"Note saved: {file_path}")
    except OSError as error:
        print(f"Could not save the note: {error}")


def list_notes():
    if not NOTES_FOLDER.exists():
        print("No notes found.")
        return

    note_files = sorted(NOTES_FOLDER.glob("*.md"))

    if not note_files:
        print("No notes found.")
        return

    print("\nSaved notes:")
    for index, note_file in enumerate(note_files, start=1):
        print(f"{index}. {note_file.stem}")


def read_note():
    if not NOTES_FOLDER.exists():
        print("No notes found.")
        return

    note_files = sorted(NOTES_FOLDER.glob("*.md"))

    if not note_files:
        print("No notes found.")
        return

    list_notes()

    try:
        number = int(input("Enter the note number to read: "))
        if number < 1 or number > len(note_files):
            print("Please enter a number from the list.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    try:
        content = note_files[number - 1].read_text(encoding="utf-8")
        print("\n" + content)
    except OSError as error:
        print(f"Could not read the note: {error}")


def main():
    while True:
        print("\n===== Markdown Notes App =====")
        print("1. Create a note")
        print("2. List notes")
        print("3. Read a note")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            create_note()
        elif choice == "2":
            list_notes()
        elif choice == "3":
            read_note()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Choose a number from 1 to 4.")


if __name__ == "__main__":
    main()