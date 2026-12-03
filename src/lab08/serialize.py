
import json
from pathlib import Path

from src.lab08.models import student_to_dict, student_from_dict


def students_to_json(students, path):
    data = []

    for i, student in enumerate(students, start=1):
        try:
            data.append(student_to_dict(student))
        except ValueError as e:
            raise ValueError(f"Ошибка в записи №{i}: {e}") from e

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("JSON должен содержать список студентов")

    students = []

    for i, student in enumerate(data, start=1):
        try:
            students.append(student_from_dict(student))
        except ValueError as e:
            raise ValueError(f"Ошибка в записи №{i}: {e}") from e

    return students



if __name__ == "__main__":
    print("Чтение из data/lab08/students_input.json")
    print("Сохранение в data/lab08/students_output.json")

    try:
        students_list = students_from_json(
            "data/lab08/students_input.json"
        )

        students_to_json(
            students_list,
            "data/lab08/students_output.json"
        )

        restored = students_from_json(
            "data/lab08/students_output.json"
        )

        print("Загружено студентов:", len(students_list))
        print("Сохранение выполнено успешно")
        print("Данные после загрузки совпадают:", restored == students_list)

    except ValueError as e:
        print(f"Ошибка: {e}")

    print("\nПроверка некорректного JSON:")

    try:
        students_from_json("data/lab08/students_bad.json")
    except ValueError as e:
        print(f"Перехвачена ожидаемая ошибка: {e}")
