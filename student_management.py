import json
from pathlib import Path

DATA_FILE = Path("students.json")

def load_students():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []

def save_students(students):
    DATA_FILE.write_text(json.dumps(students, indent=4), encoding="utf-8")

def add_student(students):
    student = {
        "id": input("Student ID: ").strip(),
        "name": input("Student name: ").strip(),
        "course": input("Course: ").strip(),
        "email": input("Email: ").strip()
    }
    if not student["id"] or any(s["id"] == student["id"] for s in students):
        print("ID is required and must be unique.")
        return
    students.append(student)
    save_students(students)
    print("Student added successfully.")

def view_students(students):
    if not students:
        print("No student records found.")
        return
    print("\n{:<12} {:<24} {:<20} {}".format("ID", "NAME", "COURSE", "EMAIL"))
    print("-" * 78)
    for s in students:
        print("{:<12} {:<24} {:<20} {}".format(
            s["id"], s["name"], s["course"], s["email"]
        ))

def search_student(students):
    key = input("Enter student ID or name: ").strip().lower()
    matches = [s for s in students if key == s["id"].lower()
               or key in s["name"].lower()]
    if matches:
        for s in matches:
            print(s)
    else:
        print("Student not found.")

def update_student(students):
    sid = input("Enter student ID to update: ").strip()
    for s in students:
        if s["id"] == sid:
            for field in ("name", "course", "email"):
                value = input(f"New {field} (press Enter to keep current): ").strip()
                if value:
                    s[field] = value
            save_students(students)
            print("Student updated successfully.")
            return
    print("Student ID not found.")

def delete_student(students):
    sid = input("Enter student ID to delete: ").strip()
    remaining = [s for s in students if s["id"] != sid]
    if len(remaining) == len(students):
        print("Student ID not found.")
    else:
        save_students(remaining)
        students[:] = remaining
        print("Student deleted successfully.")

def main():
    students = load_students()
    actions = {
        "1": add_student, "2": view_students, "3": search_student,
        "4": update_student, "5": delete_student
    }
    while True:
        print("\n=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add student\n2. View students\n3. Search student")
        print("4. Update student\n5. Delete student\n0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Thank you.")
            break
        action = actions.get(choice)
        if action:
            action(students)
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
