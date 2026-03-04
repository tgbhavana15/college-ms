"""
College Management System (CLI)

Data model (in-memory dictionaries):

data = {
                "A": {
                    "students": [
                        {"name": str, "roll_number": str, "marks": int}
                    ]
                },
                ...
            },
            "lecturers": [
                {"name": str, "subject": str, "salary": int}
            ]
        },
        ...
    }
}

Run: python college_management.py
"""

from typing import Dict, List, Optional


# -------------------------------
# In-memory data store
# -------------------------------
DataStore = Dict[str, Dict]


def create_empty_store() -> DataStore:
    return {"branches": {}}


store: DataStore = create_empty_store()


# -------------------------------
# Utility helpers
# -------------------------------
def normalize_key(text: str) -> str:
    return text.strip().upper()


def prompt_input(prompt_text: str) -> str:
    try:
        return input(prompt_text)
    except (EOFError, KeyboardInterrupt):
        print("\nExiting.")
        raise SystemExit(0)


def prompt_int(prompt_text: str) -> int:
    while True:
        value = prompt_input(prompt_text)
        try:
            return int(value)
        except ValueError:
            print("Please enter a valid integer.")


def ensure_branch(branch_name: str) -> Dict:
    key = normalize_key(branch_name)
    branches = store["branches"]
    if key not in branches:
        branches[key] = {"sections": {}, "lecturers": []}
    return branches[key]


def ensure_section(branch: Dict, section_name: str) -> Dict:
    key = normalize_key(section_name)
    sections = branch["sections"]
    if key not in sections:
        sections[key] = {"students": []}
    return sections[key]


# -------------------------------
# Student flows
# -------------------------------
def add_student_flow() -> None:
    print("\nAdd Student")
    branch_name = prompt_input("Enter branch (e.g., MCA, MBA, CSE): ")
    section_name = prompt_input("Enter section (e.g., A, B, C): ")

    student_name = prompt_input("Enter student name: ")
    roll_number = prompt_input("Enter roll number: ")
    marks = prompt_int("Enter marks (integer): ")

    branch = ensure_branch(branch_name)
    section = ensure_section(branch, section_name)

    student = {
        "name": student_name.strip(),
        "roll_number": roll_number.strip(),
        "marks": marks,
    }
    section["students"].append(student)
    print(f"Student added to {normalize_key(branch_name)} - {normalize_key(section_name)}.")


def list_students_flow() -> None:
    print("\nView Students")
    branch_name = prompt_input("Enter branch (leave empty for all): ")
    section_name = prompt_input("Enter section (leave empty for all): ")

    branches = store["branches"]
    if not branches:
        print("No data available.")
        return

    def iter_students():
        for b_name, b in branches.items():
            if branch_name and b_name != normalize_key(branch_name):
                continue
            for s_name, s in b["sections"].items():
                if section_name and s_name != normalize_key(section_name):
                    continue
                for student in s["students"]:
                    yield b_name, s_name, student

    count = 0
    for b_name, s_name, student in iter_students():
        count += 1
        print(
            f"[{count}] Branch: {b_name} | Section: {s_name} | "
            f"Name: {student['name']} | Roll: {student['roll_number']} | Marks: {student['marks']}"
        )
    if count == 0:
        print("No students found for the given filters.")


# -------------------------------
# Lecturer flows (per branch)
# -------------------------------
def add_lecturer_flow() -> None:
    print("\nAdd Lecturer")
    branch_name = prompt_input("Enter branch (e.g., MCA, MBA, CSE): ")
    lecturer_name = prompt_input("Enter lecturer name: ")
    subject = prompt_input("Enter subject: ")
    salary = prompt_int("Enter salary (integer): ")

    branch = ensure_branch(branch_name)
    lecturer = {
        "name": lecturer_name.strip(),
        "subject": subject.strip(),
        "salary": salary,
    }
    branch["lecturers"].append(lecturer)
    print(f"Lecturer added to {normalize_key(branch_name)}.")


def list_lecturers_flow() -> None:
    print("\nView Lecturers")
    branch_name = prompt_input("Enter branch (leave empty for all): ")

    branches = store["branches"]
    if not branches:
        print("No data available.")
        return

    def iter_lecturers():
        for b_name, b in branches.items():
            if branch_name and b_name != normalize_key(branch_name):
                continue
            for lecturer in b["lecturers"]:
                yield b_name, lecturer

    count = 0
    for b_name, lecturer in iter_lecturers():
        count += 1
        print(
            f"[{count}] Branch: {b_name} | Name: {lecturer['name']} | "
            f"Subject: {lecturer['subject']} | Salary: {lecturer['salary']}"
        )
    if count == 0:
        print("No lecturers found for the given filters.")


# -------------------------------
# Seed helpers (optional)
# -------------------------------
def seed_example_data() -> None:
    mca = ensure_branch("MCA")
    cse = ensure_branch("CSE")

    ensure_section(mca, "A")["students"].extend(
        [
            {"name": "Alice", "roll_number": "MCA-A-01", "marks": 88},
            {"name": "Bob", "roll_number": "MCA-A-02", "marks": 92},
        ]
    )
    ensure_section(mca, "B")["students"].append(
        {"name": "Carol", "roll_number": "MCA-B-01", "marks": 79}
    )
    mca["lecturers"].extend(
        [
            {"name": "Dr. Rao", "subject": "Maths", "salary": 75000},
            {"name": "Ms. Iyer", "subject": "DBMS", "salary": 68000},
        ]
    )

    ensure_section(cse, "A")["students"].append(
        {"name": "David", "roll_number": "CSE-A-01", "marks": 85}
    )
    cse["lecturers"].append(
        {"name": "Mr. Khan", "subject": "Data Structures", "salary": 70000}
    )


# -------------------------------
# CLI Menu
# -------------------------------
def print_menu() -> None:
    print("\n=== College Management System ===")
    print("1. Add Student")
    print("2. View Students")
    print("3. Add Lecturer")
    print("4. View Lecturers")
    print("5. Seed Example Data")
    print("0. Exit")


def main() -> None:
    while True:
        print_menu()
        choice = prompt_input("Choose an option: ").strip()
        if choice == "1":
            add_student_flow()
        elif choice == "2":
            list_students_flow()
        elif choice == "3":
            add_lecturer_flow()
        elif choice == "4":
            list_lecturers_flow()
        elif choice == "5":
            seed_example_data()
            print("Seeded sample data.")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()


