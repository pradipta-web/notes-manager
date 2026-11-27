import json
import os
from datetime import datetime

NOTES_FILE = "notes.json"


def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []

    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_notes(notes):
    with open(NOTES_FILE, "w", encoding="utf-8") as file:
        json.dump(notes, file, indent=4, ensure_ascii=False)


def generate_id(notes):
    if not notes:
        return 1

    return max(note["id"] for note in notes) + 1


def add_note():
    notes = load_notes()

    print("\n=== ADD NEW NOTE ===")

    title = input("Enter note title: ").strip()
    if not title:
        print("Title cannot be empty!")
        return

    content = input("Enter note content: ").strip()
    if not content:
        print("Content cannot be empty!")
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    note = {
        "id": generate_id(notes),
        "title": title,
        "content": content,
        "created_at": now,
        "updated_at": now
    }

    notes.append(note)
    save_notes(notes)

    print("\nNote added successfully!")


def view_notes():
    notes = load_notes()

    print("\n=== ALL NOTES ===")

    if not notes:
        print("No notes found.")
        return

    for note in notes:
        print(f"\nID: {note['id']}")
        print(f"Title: {note['title']}")
        print(f"Created: {note['created_at']}")
        print("-" * 40)


def view_note_details():
    notes = load_notes()

    try:
        note_id = int(input("\nEnter note ID: "))
    except ValueError:
        print("Invalid ID!")
        return

    note = next((n for n in notes if n["id"] == note_id), None)

    if not note:
        print("Note not found!")
        return

    print("\n=== NOTE DETAILS ===")
    print(f"ID: {note['id']}")
    print(f"Title: {note['title']}")
    print(f"Content: {note['content']}")
    print(f"Created: {note['created_at']}")
    print(f"Updated: {note['updated_at']}")


def search_notes():
    notes = load_notes()

    keyword = input("\nEnter title keyword: ").strip().lower()

    if not keyword:
        print("Search keyword cannot be empty!")
        return

    results = [
        note for note in notes
        if keyword in note["title"].lower()
    ]

    print("\n=== SEARCH RESULTS ===")

    if not results:
        print("No matching notes found.")
        return

    for note in results:
        print(f"\nID: {note['id']}")
        print(f"Title: {note['title']}")
        print(f"Created: {note['created_at']}")


def edit_note():
    notes = load_notes()

    try:
        note_id = int(input("\nEnter note ID to edit: "))
    except ValueError:
        print("Invalid ID!")
        return

    note = next((n for n in notes if n["id"] == note_id), None)

    if not note:
        print("Note not found!")
        return

    print("\nLeave input empty to keep the existing value.")

    new_title = input(f"New title [{note['title']}]: ").strip()
    new_content = input("New content: ").strip()

    if new_title:
        note["title"] = new_title

    if new_content:
        note["content"] = new_content

    note["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    save_notes(notes)

    print("\nNote updated successfully!")


def delete_note():
    notes = load_notes()

    try:
        note_id = int(input("\nEnter note ID to delete: "))
    except ValueError:
        print("Invalid ID!")
        return

    note = next((n for n in notes if n["id"] == note_id), None)

    if not note:
        print("Note not found!")
        return

    confirmation = input(
        f"Delete '{note['title']}'? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    notes.remove(note)
    save_notes(notes)

    print("\nNote deleted successfully!")


def main():
    while True:
        print("\n" + "=" * 45)
        print("             PYTHON NOTES MANAGER")
        print("=" * 45)

        print("1. Add Note")
        print("2. View All Notes")
        print("3. View Note Details")
        print("4. Search Notes")
        print("5. Edit Note")
        print("6. Delete Note")
        print("7. Exit")

        print("=" * 45)

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_note()

        elif choice == "2":
            view_notes()

        elif choice == "3":
            view_note_details()

        elif choice == "4":
            search_notes()

        elif choice == "5":
            edit_note()

        elif choice == "6":
            delete_note()

        elif choice == "7":
            print("\nThank you for using Python Notes Manager!")
            break

        else:
            print("\nInvalid option! Please choose 1-7.")


if __name__ == "__main__":
    main()