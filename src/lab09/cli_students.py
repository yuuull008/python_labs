import argparse
import sys

from src.lab08.models import format_student, make_student
from src.lab09.group import (add_student, find_students, list_students, remove_student, update_student)

DEFAULT_DB = "data/lab09/students.csv"


def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--db", default=DEFAULT_DB, help="путь к CSV-хранилищу")

    parser = argparse.ArgumentParser(prog="cli_students", description="Студенты в CSV: add, list, find, remove, update")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add", parents=[common], help="добавить студента")
    p.add_argument("--fio", required=True)
    p.add_argument("--birthdate", required=True, help="ГГГГ-ММ-ДД")
    p.add_argument("--group", required=True)
    p.add_argument("--gpa", type=float, required=True)

    p = sub.add_parser("list", parents=[common], help="вывести всех студентов")
    p.add_argument("--sort", choices=["fio", "gpa"])

    p = sub.add_parser("find", parents=[common], help="поиск по подстроке в ФИО")
    p.add_argument("--q", required=True, help="подстрока")

    p = sub.add_parser("remove", parents=[common], help="удалить по ФИО")
    p.add_argument("--fio", required=True)

    p = sub.add_parser("update", parents=[common], help="изменить поля студента")
    p.add_argument("--fio", required=True)
    p.add_argument("--gpa", type=float)
    p.add_argument("--group")
    p.add_argument("--birthdate")
    return parser


def print_students(students):
    if not students:
        print("Студентов нет")
    for s in students:
        print(format_student(s))


def run(args):
    """Выполняет подкоманду. Ошибки данных — ValueError/KeyError."""
    if args.command == "add":
        student = make_student(args.fio, args.birthdate, args.group, args.gpa)
        add_student(args.db, student)
        print("Добавлен:", format_student(student))
    elif args.command == "list":
        print_students(list_students(args.db, args.sort))
    elif args.command == "find":
        print_students(find_students(args.db, args.q))
    elif args.command == "remove":
        print("Удалено записей:", remove_student(args.db, args.fio))
    elif args.command == "update":
        fields = {name: getattr(args, name)
                  for name in ("gpa", "group", "birthdate")
                  if getattr(args, name) is not None}
        if not fields:
            raise ValueError("update: укажите хотя бы одно из --gpa, --group, --birthdate")
        if not update_student(args.db, args.fio, **fields):
            raise ValueError(f"студент {args.fio!r} не найден")
        print("Обновлено:", args.fio)


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        run(args)
    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())