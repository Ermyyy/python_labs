import argparse
import csv
import sys

from src.lab08.models import format_student
from src.lab09.group import (
    add_student,
    ensure_storage,
    find_students,
    list_students,
    remove_student,
    update_student,
)


def main():
    parser = argparse.ArgumentParser(description="База данных студентов на CSV")
    parser.add_argument("--db", default="data/lab09/students.csv", help="Путь к CSV")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="Добавить студента")
    add.add_argument("--fio", required=True)
    add.add_argument("--birthdate", required=True)
    add.add_argument("--group", required=True)
    add.add_argument("--gpa", required=True)

    listing = commands.add_parser("list", help="Вывести студентов")
    listing.add_argument("--sort", choices=["fio", "gpa"])

    find = commands.add_parser("find", help="Поиск по части ФИО")
    find.add_argument("--q", required=True)

    remove = commands.add_parser("remove", help="Удалить по ФИО")
    remove.add_argument("--fio", required=True)

    update = commands.add_parser("update", help="Обновить студента")
    update.add_argument("--fio", required=True)
    update.add_argument("--birthdate")
    update.add_argument("--group")
    update.add_argument("--gpa")
    
    for command in (add, listing, find, remove, update):
        command.add_argument("--db", default=argparse.SUPPRESS, help="Путь к CSV")

    args = parser.parse_args()

    try:
        if args.command == "add":
            student = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": float(args.gpa),
            }
            add_student(args.db, student)
            print("Студент добавлен")

        else:
            ensure_storage(args.db)

            if args.command == "list":
                for student in list_students(args.db, args.sort):
                    print(format_student(student))

            elif args.command == "find":
                for student in find_students(args.db, args.q):
                    print(format_student(student))

            elif args.command == "remove":
                count = remove_student(args.db, args.fio)
                print(f"Удалено записей: {count}")

            elif args.command == "update":
                fields = {}
                for key in ("birthdate", "group", "gpa"):
                    value = getattr(args, key)
                    if value is not None:
                        fields[key] = value
                if "gpa" in fields:
                    fields["gpa"] = float(fields["gpa"])

                if update_student(args.db, args.fio, **fields):
                    print("Студент обновлён")
                else:
                    raise ValueError("Студент не найден")

    except (ValueError, KeyError, OSError, csv.Error) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
