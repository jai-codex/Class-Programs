from note import PersonalNote, WorkNote

notes = []

while True:

    print("\n----Notes Manager----")
    print("1. Add Personal Note")
    print("2. Add Work Note")
    print("3. Show Notes")
    print("4. Search Note")
    print("5. Update Note")
    print("6. Delete Note")
    print("7. Save")
    print("8. Load")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Enter title: ")
        content = input("Enter content: ")
        note = PersonalNote(title, content)
        notes.append(note)
        print("Personal Note Added!")
    elif choice == "2":
        title = input("Enter title: ")
        content = input("Enter content: ")
        note = WorkNote(title, content)
        notes.append(note)
        print("Work Note Added!")
    elif choice == "3":
        if len(notes) == 0:
            print("No notes available!")
        else:
            for note in notes:
                note.show_details()
    elif choice == "4":
        title = input("Enter title to search: ")
        found = False
        for note in notes:
            if note.get_title().lower() == title.lower():
                note.show_details()
                found = True
                break
        if not found:
            print("Note not found!")
    elif choice == "5":
        title = input("Enter title to update: ")
        found = False
        for note in notes:
            if note.get_title().lower() == title.lower():
                new_title = input("Enter new title: ")
                new_content = input("Enter new content: ")
                note.set_title(new_title)
                note.set_content(new_content)
                print("Note updated successfully!")
                found = True
                break
        if not found:
            print("Note not found!")
    elif choice == "6":
        title = input("Enter title to delete: ")
        found = False
        for note in notes:
            if note.get_title().lower() == title.lower():
                notes.remove(note)
                print("Note deleted successfully!")
                found = True
                break
        if not found:
            print("Note not found!")
    elif choice == "7":
        file = open("notesx.txt", "w")
        for note in notes:
            if isinstance(note, PersonalNote):
                note_type = "Personal"
            else:
                note_type = "Work"
            file.write(f"{note_type}:{note.get_title()}:{note.get_content()}\n")
        file.close()
        print("Notes saved successfully!")
    elif choice == "8":
        notes.clear()
        try:
            file = open("notesx.txt", "r")
            for line in file:
                note_type, title, content = line.strip(),split(":")
                if note_type == "personal":
                    note = PersonalNote(title, content)
                else:
                    note = WorkNote(title, content)
                noted.append(note)
            file.close()
            print("Notes loaded successfully!")
        except FileNotFoundError:
            print("notesx.txt not found")
    elif choice == "9":
        print("Thank you for using!")
        break
    else:
        print("Invalid input!")
