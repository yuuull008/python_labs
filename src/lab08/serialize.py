import json
from pathlib import Path

from .models import format_student, student_from_dict, student_to_dict


def students_to_json(students: list, path) -> None:
    """Сохраняет список записей в JSON-массив."""
    data = [student_to_dict(s) for s in students]
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)  
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path) -> list:
    """Читает JSON-массив записей. Политика strict: первая битая запись -> ValueError."""
    src = Path(path)
    if not src.is_file():
        raise FileNotFoundError(f"Файл не найден: {src}")
    with open(src, encoding="utf-8") as f:
        raw = json.load(f)
    if not isinstance(raw, list):
        raise ValueError("В файле должен быть JSON-массив")

    students = []
    for number, item in enumerate(raw, start=1):
        try:
            students.append(student_from_dict(item))
        except ValueError as e:
            raise ValueError(f"Запись №{number}: {e}") from None
    return students


if __name__ == "__main__":
    base = Path("data/lab08")
    students = students_from_json(base / "students_input.json")
    for s in students:
        print(format_student(s))
    students_to_json(students, base / "students_output.json")
    print(f"Записано: {len(students)}")
