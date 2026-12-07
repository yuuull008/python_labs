# ЛР9. «База данных» на CSV: CRUD-функции над students.csv и CLI

## Формат CSV
Файл `data/lab09/students.csv`. Первая строка заголовок, дальше по одной строке на студента:
```
fio,birthdate,group,gpa
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
```

## CRUD

| Операция | Назначение | Функция |
|---|---|---|
| Create | добавление записи | `add_student` |
| Read | чтение и поиск | `list_students`, `find_students` |
| Update | изменение записи | `update_student` |
| Delete | удаление записи | `remove_student` |


## Задание A. Хранилище и CRUD (group.py)

### Импорты
- `csv`: чтение и запись CSV;
- `Path` из `pathlib`: работа с путями и создание папок;
- `STUDENT_FIELDS`, `student_from_dict`, `validate_student`: из ЛР8, перечень полей записи, сборка записи из словаря с проверкой и проверка готовой записи.

```python
import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = list(STUDENT_FIELDS) 
```

### ensure_storage
Если файла нет, создаёт недостающие папки и пишет в новый файл только строку-заголовок. Если файл уже есть, ничего не делает.
```python
def ensure_storage(path):
    """Создаёт файл с заголовком и недостающие папки, если файла ещё нет."""
    path = Path(path)
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(HEADER)
```

### row_to_student (вспомогательная)
Принимает строку CSV (словарь из строк) и возвращает проверенную запись. Сначала переводит `gpa` из строки в `float` (если не получается, `ValueError` с понятным текстом), затем вызывает `student_from_dict` из ЛР8. Перевод делается именно здесь, до проверки: `student_from_dict` принимает число, а не строку.
```python
def row_to_student(row):
    """Строка CSV (словарь из строк) -> проверенная запись Student.

    Из CSV всё приходит строкой, поэтому gpa превращаем в число здесь,
    до проверки: иначе "4.3" и "10.0" сравнивались бы как текст.
    """
    gpa = row.get("gpa")
    if isinstance(gpa, str):
        try:
            row["gpa"] = float(gpa)
        except ValueError:
            raise ValueError(f"gpa: не число, получено {gpa!r}") from None
    return student_from_dict(row)
```

### load_students
Сначала вызывает `ensure_storage`, поэтому работает и на новом хранилище. Читает файл через `csv.DictReader` и проверяет заголовок: если его нет или колонки не те (лишние, недостающие), будет `ValueError`. Каждая строка превращается в запись через `_row_to_student`. При ошибке в сообщении указывается номер строки файла (нумерация с 2, потому что первая строка заголовок). Лишние или недостающие ячейки в строке тоже дают `ValueError`.
```python
def load_students(path):
    """Читает все записи из CSV. Плохой заголовок или строка -> ValueError."""
    ensure_storage(path)
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"{path}: нет строки-заголовка {','.join(HEADER)}")
        if set(reader.fieldnames) != set(HEADER):
            raise ValueError(
                f"{path}: ожидался заголовок {','.join(HEADER)}, "
                f"получено {','.join(reader.fieldnames)}")
        students = []
        for line_no, row in enumerate(reader, start=2):
            try:
                students.append(row_to_student(row))
            except ValueError as e:
                raise ValueError(f"{path}, строка {line_no}: {e}") from None
    return students
```

### save_students
Перед записью проверяет каждую запись через `validate_student`, то есть некорректные данные в файл не попадают. Затем перезаписывает файл целиком: заголовок и все записи через `csv.DictWriter`. Параметр `newline=""` нужен, чтобы в Windows между строками не появлялись пустые строки, `encoding="utf-8"` сохраняет русские буквы.
```python
def save_students(path, students):
    """Перезаписывает файл целиком: заголовок и все записи."""
    for s in students:
        validate_student(s)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)
```

### add_student (Create)
Проверяет новую запись, загружает студентов, добавляет копию записи в конец (с `gpa` в виде `float`) и сохраняет файл.
```python
def add_student(path, student):
    """Проверяет запись и дописывает её в конец."""
    validate_student(student)
    students = load_students(path)
    students.append({
        "fio": student["fio"],
        "birthdate": student["birthdate"],
        "group": student["group"],
        "gpa": float(student["gpa"]),
    })
    save_students(path, students)
```

### list_students (Read)
Возвращает всех студентов. Параметр `sort_by` допускает `None`, `"fio"` и `"gpa"`; любое другое значение даёт `ValueError`. Сортировка через `sorted(..., key=...)`. Так как `gpa` при чтении уже число, сортировка по баллу числовая.
```python
def list_students(path, sort_by=None):
    """Все студенты; sort_by: None, "fio" или "gpa"."""
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"sort_by: ожидалось None, 'fio' или 'gpa', получено {sort_by!r}")
    students = load_students(path)
    if sort_by is None:
        return students
    return sorted(students, key=lambda s: s[sort_by])
```

### find_students (Read)
Возвращает записи, у которых искомая подстрока входит в ФИО. Регистр не учитывается: и подстрока, и ФИО приводятся к нижнему регистру.
```python
def find_students(path, substr):
    """Студенты, у которых substr входит в ФИО (регистр не важен)."""
    needle = substr.casefold()
    return [s for s in load_students(path) if needle in s["fio"].casefold()]
```

### remove_student (Delete)
Удаляет **все** записи, ФИО которых полностью совпадает с переданным. Строит новый список без них, и если что-то удалено, сохраняет файл. Возвращает количество удалённых записей (0, если таких нет).
```python
def remove_student(path, fio):
    """Удаляет все записи с таким ФИО, возвращает, сколько удалено."""
    students = load_students(path)
    left = [s for s in students if s["fio"] != fio]
    removed = len(students) - len(left)
    if removed:
        save_students(path, left)
    return removed
```

### update_student (Update)
Сначала проверяет названия полей: неизвестное даёт `KeyError`. Затем ищет первую запись с таким ФИО, делает её копию, меняет переданные поля и проверяет результат через `validate_student` ещё до сохранения. Возвращает `True`, если студент найден и обновлён, иначе `False`.
```python
def update_student(path, fio, **fields):
    """Обновляет поля первой записи с таким ФИО. True, если запись найдена."""
    unknown = [k for k in fields if k not in STUDENT_FIELDS]
    if unknown:
        raise KeyError(f"неизвестные поля: {unknown}")
    students = load_students(path)
    for i, s in enumerate(students):
        if s["fio"] == fio:
            new = {key: s[key] for key in STUDENT_FIELDS}  # копия
            new.update(fields)
            validate_student(new)  # результат проверяем до сохранения
            new["gpa"] = float(new["gpa"])
            students[i] = new
            save_students(path, students)
            return True
    return False
```

## Задание B. Консольный интерфейс (cli_students.py)

### Импорты
- `argparse`: разбор аргументов командной строки и подкоманд;
- `sys`: вывод ошибок в `stderr` и код завершения программы;
- `make_student`, `format_student`: из ЛР8, создание проверенной записи и красивый вывод;
- функции CRUD из `group.py`.

```python
import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = list(STUDENT_FIELDS)
```

### Настройка argparse
Общий параметр `--db` (путь к хранилищу, по умолчанию `data/lab09/students.csv`) описан один раз в отдельном парсере `common` и подключается к каждой подкоманде через `parents`. Поэтому его указывают после имени подкоманды, например `list --db other.csv`.

Реализованы пять подкоманд:

| Подкоманда | Аргументы | Назначение |
|---|---|---|
| `add` | `--fio`, `--birthdate`, `--group`, `--gpa` (все обязательные) | добавить студента |
| `list` | `--sort fio\|gpa` | вывести список |
| `find` | `--q` | поиск по подстроке в ФИО |
| `remove` | `--fio` | удалить, печатает сколько удалено |
| `update` | `--fio`, а также `--gpa`, `--group`, `--birthdate` по желанию | изменить поля |

```python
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
```

### Вывод и выполнение подкоманд
Список выводится по одной записи на строку через `format_student`. В `update` из переданных пользователем полей собирается словарь `fields` (только те, что указаны), и он передаётся в `update_student` распаковкой `**fields`. Если не указано ни одного поля или студент не найден, возникает `ValueError` с понятным текстом.
```python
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
```

### main и обработка ошибок
Ошибки валидации и неизвестных полей перехватываются через `try/except (ValueError, KeyError)`. Сообщение печатается понятным текстом в `stderr` (`file=sys.stderr`), и функция возвращает код 1. При успехе возвращается 0. Код возврата передаётся в систему через `sys.exit(main())`. Неверные аргументы командной строки (например `--sort name`) обрабатывает сам `argparse` с кодом 2.
```python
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
```

## Проверка работы программы
Запуск из корня репозитория: `python -m src.lab09.cli_students <команда>`.

### Исходное содержимое students.csv
```
fio,birthdate,group,gpa
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
```

### Добавление студента
```
python -m src.lab09.cli_students add --fio "Петров Пётр" --birthdate 2007-03-15 --group БИВТ-26-6-2 --gpa 3.8
python -m src.lab09.cli_students add --fio "Сидорова Анна" --birthdate 2008-01-30 --group БИВТ-26-6-1 --gpa 5
```
![Добавление студента](../../images/lab09/img01.PNG)

### Вывод и сортировка списка
```
python -m src.lab09.cli_students list
python -m src.lab09.cli_students list --sort gpa
```
![Вывод и сортировка](../../images/lab09/img02.PNG)

### Поиск, обновление и удаление
```
python -m src.lab09.cli_students find --q иван
python -m src.lab09.cli_students update --fio "Петров Пётр" --gpa 4.1
python -m src.lab09.cli_students remove --fio "Сидорова Анна"
```

![Поиск, обновление и удаление](../../images/lab09/img03.PNG)

### Проверка некорректных данных
```
python -m src.lab09.cli_students add --fio "Орлов Олег" --birthdate 2007-05-01 --group БИВТ-26-6-1 --gpa 7
```
![Ошибка при неверном gpa](../../images/lab09/img04.PNG)

### Итоговое содержимое students.csv
![Итоговое содержимое students.csv](../../images/lab09/img05.PNG)
