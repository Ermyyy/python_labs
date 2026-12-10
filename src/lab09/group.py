import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student


def ensure_storage(path):
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
            writer.writeheader()


def load_students(path):
    students = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError("Неверный заголовок CSV: нужен fio,birthdate,group,gpa")

        for row in reader:
            if None in row or None in row.values():
                raise ValueError("Неверное количество колонок в CSV")
            try:
                row["gpa"] = float(row["gpa"])
            except ValueError:
                raise ValueError("GPA должен быть числом") from None
            students.append(student_from_dict(row))

    return students


def save_students(path, students):
    for student in students:
        validate_student(student)

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student(path, student):
    validate_student(student)
    ensure_storage(path)
    students = load_students(path)
    students.append(student)
    save_students(path, students)


def list_students(path, sort_by=None):
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("Сортировать можно только по fio или gpa")

    students = load_students(path)
    if sort_by is not None:
        students = sorted(students, key=lambda student: student[sort_by])
    return students


def find_students(path, substr):
    students = load_students(path)
    substr = substr.casefold()
    return [student for student in students if substr in student["fio"].casefold()]


def remove_student(path, fio):
    students = load_students(path)
    remaining = [student for student in students if student["fio"] != fio]
    save_students(path, remaining)
    return len(students) - len(remaining)


def update_student(path, fio, **fields):
    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(key)

    students = load_students(path)
    for student in students:
        if student["fio"] == fio:
            student.update(fields)
            validate_student(student)
            save_students(path, students)
            return True
    return False
