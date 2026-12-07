import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = list(STUDENT_FIELDS)  


def ensure_storage(path):
    """Создаёт файл с заголовком и недостающие папки, если файла ещё нет."""
    path = Path(path)
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(HEADER)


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


def list_students(path, sort_by=None):
    """Все студенты; sort_by: None, "fio" или "gpa"."""
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"sort_by: ожидалось None, 'fio' или 'gpa', получено {sort_by!r}")
    students = load_students(path)
    if sort_by is None:
        return students
    return sorted(students, key=lambda s: s[sort_by])


def find_students(path, substr):
    """Студенты, у которых substr входит в ФИО (регистр не важен)."""
    needle = substr.casefold()
    return [s for s in load_students(path) if needle in s["fio"].casefold()]


def remove_student(path, fio):
    """Удаляет все записи с таким ФИО, возвращает, сколько удалено."""
    students = load_students(path)
    left = [s for s in students if s["fio"] != fio]
    removed = len(students) - len(left)
    if removed:
        save_students(path, left)
    return removed


def update_student(path, fio, **fields):
    """Обновляет поля первой записи с таким ФИО. True, если запись найдена."""
    unknown = [k for k in fields if k not in STUDENT_FIELDS]
    if unknown:
        raise KeyError(f"неизвестные поля: {unknown}")
    students = load_students(path)
    for i, s in enumerate(students):
        if s["fio"] == fio:
            new = {key: s[key] for key in STUDENT_FIELDS}  
            new.update(fields)
            validate_student(new)  
            new["gpa"] = float(new["gpa"])
            students[i] = new
            save_students(path, students)
            return True
    return False