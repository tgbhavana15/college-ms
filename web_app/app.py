"""
College Management System (Web Application)

Run: python app.py
Visit: http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, redirect, url_for, flash
from typing import Dict, List

app = Flask(__name__)
app.secret_key = 'college_management_secret_key'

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
    return text.strip().upper() if text else ""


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
# Routes
# -------------------------------
@app.route('/')
def index():
    """Home page - dashboard"""
    branches = store["branches"]
    total_students = 0
    total_lecturers = 0
    
    for branch in branches.values():
        for section in branch["sections"].values():
            total_students += len(section["students"])
        total_lecturers += len(branch["lecturers"])
    
    return render_template('index.html', 
                         branches=branches,
                         total_students=total_students,
                         total_lecturers=total_lecturers)


@app.route('/students', methods=['GET'])
def students():
    """View students"""
    branch_name = request.args.get('branch', '')
    section_name = request.args.get('section', '')
    
    branches = store["branches"]
    if not branches:
        return render_template('students.html', students=[], branches=branches)

    student_list = []
    for b_name, b in branches.items():
        if branch_name and b_name != normalize_key(branch_name):
            continue
        for s_name, s in b["sections"].items():
            if section_name and s_name != normalize_key(section_name):
                continue
            for student in s["students"]:
                student_list.append({
                    'branch': b_name,
                    'section': s_name,
                    'name': student['name'],
                    'roll_number': student['roll_number'],
                    'marks': student['marks']
                })

    return render_template('students.html', students=student_list, branches=branches)


@app.route('/students/add', methods=['GET', 'POST'])
def add_student():
    """Add new student"""
    if request.method == 'POST':
        branch_name = request.form.get('branch', '').strip()
        section_name = request.form.get('section', '').strip()
        student_name = request.form.get('name', '').strip()
        roll_number = request.form.get('roll_number', '').strip()
        marks = request.form.get('marks', '')

        if not all([branch_name, section_name, student_name, roll_number, marks]):
            flash('All fields are required!', 'danger')
            return redirect(url_for('add_student'))

        try:
            marks = int(marks)
        except ValueError:
            flash('Marks must be a valid integer!', 'danger')
            return redirect(url_for('add_student'))

        branch = ensure_branch(branch_name)
        section = ensure_section(branch, section_name)

        student = {
            "name": student_name,
            "roll_number": roll_number,
            "marks": marks,
        }
        section["students"].append(student)
        flash(f'Student added to {normalize_key(branch_name)} - {normalize_key(section_name)} successfully!', 'success')
        return redirect(url_for('students'))

    return render_template('add_student.html')


@app.route('/lecturers', methods=['GET'])
def lecturers():
    """View lecturers"""
    branch_name = request.args.get('branch', '')
    
    branches = store["branches"]
    if not branches:
        return render_template('lecturers.html', lecturers=[], branches=branches)

    lecturer_list = []
    for b_name, b in branches.items():
        if branch_name and b_name != normalize_key(branch_name):
            continue
        for lecturer in b["lecturers"]:
            lecturer_list.append({
                'branch': b_name,
                'name': lecturer['name'],
                'subject': lecturer['subject'],
                'salary': lecturer['salary']
            })

    return render_template('lecturers.html', lecturers=lecturer_list, branches=branches)


@app.route('/lecturers/add', methods=['GET', 'POST'])
def add_lecturer():
    """Add new lecturer"""
    if request.method == 'POST':
        branch_name = request.form.get('branch', '').strip()
        lecturer_name = request.form.get('name', '').strip()
        subject = request.form.get('subject', '').strip()
        salary = request.form.get('salary', '')

        if not all([branch_name, lecturer_name, subject, salary]):
            flash('All fields are required!', 'danger')
            return redirect(url_for('add_lecturer'))

        try:
            salary = int(salary)
        except ValueError:
            flash('Salary must be a valid integer!', 'danger')
            return redirect(url_for('add_lecturer'))

        branch = ensure_branch(branch_name)
        lecturer = {
            "name": lecturer_name,
            "subject": subject,
            "salary": salary,
        }
        branch["lecturers"].append(lecturer)
        flash(f'Lecturer added to {normalize_key(branch_name)} successfully!', 'success')
        return redirect(url_for('lecturers'))

    return render_template('add_lecturer.html')


@app.route('/seed')
def seed():
    """Seed example data"""
    seed_example_data()
    flash('Sample data seeded successfully!', 'success')
    return redirect(url_for('index'))


if __name__ == "__main__":
    app.run(debug=True)
