from datetime import date
import math
import re

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

def make_student(fio, birthdate, group, gpa):
    student = {
        "fio": fio,
        "birthdate": birthdate,
        "group": group,
        "gpa": gpa
    }
    validate_student(student)
    return {
        "fio": fio.strip(),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": float(gpa)
    }

def validate_student(rec):
    if not isinstance(rec, dict):
        raise ValueError("должен быть словарь")
    
    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("Неверный набор полей")
    
    if not isinstance(rec["fio"], str) or not rec["fio"].strip():
        raise ValueError("Некорректное ФИО")
    
    if not isinstance(rec["group"], str) or not rec["group"].strip():
        raise ValueError("Некорректная группа")

    birthdate = rec["birthdate"]

    if not isinstance(birthdate, str):
        raise ValueError("Дата должна быть строкой")

    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", birthdate):
        raise ValueError("Неверный формат даты")

    try:
        birthday = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError("Такой даты не существует") from None
    
    if birthday > date.today():
        raise ValueError("Дата рождения в будущем")

    gpa = rec["gpa"]

    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("GPA должен быть числом")
    
    if not math.isfinite(gpa) or not 0 <= gpa <= 5:
        raise ValueError("GPA должен быть от 0 до 5")



def student_age(rec, today=None):
    validate_student(rec)

    if today is None:
        today = date.today()

    birthday = date.fromisoformat(rec["birthdate"])
    age = today.year - birthday.year

    if (today.month, today.day) < (birthday.month, birthday.day):
        age -= 1

    return age


def format_student(rec):
    validate_student(rec)

    parts = rec["fio"].split()
    surname = parts[0]

    initials = "".join(name[0].upper() + "." for name in parts[1:])
    fio = surname + " " + initials if initials else surname

    age = student_age(rec)

    return f'{fio} ({rec["group"]}), {age} лет, GPA {rec["gpa"]:.2f}'


def student_to_dict(rec):
    validate_student(rec)
    return rec.copy()


def student_from_dict(d):
    validate_student(d)

    return make_student(
        d["fio"],
        d["birthdate"],
        d["group"],
        d["gpa"]
    )


if __name__ == "__main__":
    student = make_student(
        "Моисеев Артём Олегович",
        "2008-10-06",
        "БИВТ-26-6-2",
        4
    )

    print("Создан студент:", student)
    print("Форматирование:", format_student(student))
    print("Возраст:", student_age(student))
    print("Копия записи:", student_to_dict(student))
    print("Восстановление:", student_from_dict(student))

    print("\nПроверка неверного GPA:")
    try:
        make_student(
            "Алексеев Алексей Евгеньич",
            "2005-05-14",
            "БИВТ-26-6-2",
            "4"
        )
    except ValueError as e:
        print(f"Перехвачена ожидаемая ошибка: {e}")

    print("\nПроверка неверной даты:")
    try:
        make_student(
            "Алексеев Алексей Евгеньич",
            "2005-02-30",
            "БИВТ-26-6-2",
            4.0
        )
    except ValueError as e:
        print(f"Перехвачена ожидаемая ошибка: {e}")
