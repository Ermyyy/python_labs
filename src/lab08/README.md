# ЛР8 – Модель данных без классов: запись Student как словарь, валидация и сериализация

**Тема:** Модель данных без классов: запись `Student` как словарь, валидация и сериализация.

**Цель:** Реализовать модель студента с фиксированными полями, проверять корректность данных, вычислять возраст и форматировать информацию, сохранять и загружать записи в JSON.

## Структура проекта

```text
src/lab08/
├── __init__.py
├── models.py
├── serialize.py
└── README.md

data/lab08/
├── students_input.json
├── students_output.json
└── students_bad.json
```

## Задание А. Модель Student (`models.py`)

Студент представляется обычным словарём, без классов. Набор ключей фиксирован константой `STUDENT_FIELDS`.

| Поле | Тип | Ограничения |
|---|---|---|
| `fio` | `str` | Непустая строка после `strip()` |
| `birthdate` | `str` | Существующая дата `YYYY-MM-DD`, не в будущем |
| `group` | `str` | Непустая строка после `strip()` |
| `gpa` | `float` | От 0 до 5; при создании допустим `int`, который приводится к `float` |

### Реализованные функции

| Функция | Назначение |
|---|---|
| `make_student()` | Создаёт студента из четырёх параметров, проверяет и нормализует значения |
| `validate_student()` | Проверяет словарь, состав ключей и допустимость значений; при ошибке вызывает `ValueError` |
| `student_age()` | Определяет полных лет на дату `today` (по умолчанию — текущую) |
| `format_student()` | Формирует строку с инициалами, группой, возрастом и GPA |
| `student_to_dict()` | Проверяет и возвращает копию записи |
| `student_from_dict()` | Проверяет словарь и восстанавливает нормализованную запись |

### Код `src/lab08/models.py`

```python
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
```

### Запуск задания А

Из корня проекта:

```bash
python -m src.lab08.models
```

Пример созданной записи:

```python
{
    "fio": "Моисеев Артём Олегович",
    "birthdate": "2008-10-06",
    "group": "БИВТ-26-6-2",
    "gpa": 4.0
}
```

Пример форматирования в декабре 2026 года:

```text
Моисеев А.О. (БИВТ-26-6-2), 18 лет, GPA 4.00
```

**Скриншот создания и проверки студента:**

![Создание и проверка студента](../../images/lab08/models.png)

## Задание Б. Сериализация (`serialize.py`)

Для сохранения списка студентов в JSON используется `json.dump()`, для загрузки — `json.load()`. При чтении каждый элемент проходит проверку через `student_from_dict()`.

| Функция | Назначение |
|---|---|
| `students_to_json(students, path)` | Проверяет записи и сохраняет JSON-массив в файл |
| `students_from_json(path)` | Читает JSON-массив, проверяет записи и возвращает список студентов |

### Код `src/lab08/serialize.py`

```python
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
```

### Примеры JSON до и после преобразования

Фрагмент `data/lab08/students_input.json`:

```json
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  }
]
```

Фрагмент `data/lab08/students_output.json` после записи и повторного чтения:

```json
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  }
]
```

При `gpa` типа `int` нормализация в `make_student()` приводит его к `float`.

### Политика обработки некорректных записей

Выбрана политика **strict**: загрузка останавливается на первой неправильной записи с `ValueError`, содержащим номер записи и причину. Неверные записи не пропускаются автоматически.

Пример некорректной записи в `students_bad.json`:

```json
{
  "fio": "Петров Пётр Сергеевич",
  "birthdate": "2006-11-20",
  "group": "БИВТ-26-6-2",
  "gpa": 7
}
```

Ожидаемое сообщение для второй записи массива:

```text
Ошибка в записи №2: GPA должен быть от 0 до 5
```

### Запуск задания Б

Из корня проекта:

```bash
python -m src.lab08.serialize
```

Программа читает `students_input.json`, сохраняет `students_output.json`, загружает его обратно и проверяет равенство исходных и восстановленных данных. Затем демонстрирует ошибку на `students_bad.json`.

При успешной проверке ожидается:

```text
Данные после загрузки совпадают: True
```

**Скриншот успешной сериализации и десериализации:**

![Корректное сохранение и загрузка студентов](../../images/lab08/roundtrip.png)

## Проверка некорректных данных

### Неверная дата рождения

Создание студента с датой `2005-02-30` вызывает `ValueError`, поскольку такой календарной даты нет.

**Скриншот ошибки даты:**

![Проверка несуществующей даты](../../images/lab08/bad_date.png)

### GPA вне допустимого диапазона

При загрузке `students_bad.json` со значением `"gpa": 7` возникает `ValueError`, в котором указаны номер записи и причина.

**Скриншот ошибки GPA:**

![Проверка некорректного среднего балла](../../images/lab08/bad_gpa.png)
