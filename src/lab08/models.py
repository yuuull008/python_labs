from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def _check_keys(rec):
    """Ключи записи: ровно STUDENT_FIELDS."""
    missing = [k for k in STUDENT_FIELDS if k not in rec]
    extra = [k for k in rec if k not in STUDENT_FIELDS]
    if missing or extra:
        raise ValueError(f"набор ключей: нет {missing}, лишние {extra}")


def _check_text(name, value):
    """Строка, которая не пуста после strip()."""
    if not isinstance(value, str) or value.strip() == "":
        raise ValueError(f"{name}: ожидалась непустая строка, получено {value!r}")


def _check_birthdate(value):
    """Строка ГГГГ-ММ-ДД, такая дата есть в календаре, и она не в будущем."""
    if not isinstance(value, str) or len(value) != 10 or value[4] != "-" or value[7] != "-":
        raise ValueError(f"birthdate: ожидался формат ГГГГ-ММ-ДД, получено {value!r}")
    try:
        born = date.fromisoformat(value)
    except ValueError:
        raise ValueError(f"birthdate: такой даты не существует: {value!r}") from None
    if born > date.today():
        raise ValueError(f"birthdate: дата в будущем: {value!r}")


def _check_gpa(value):
    """Число 0..5. bool не подходит, хотя он подкласс int."""
    if type(value) not in (int, float):
        raise ValueError(f"gpa: ожидалось число, получено {value!r}")
    if not (0 <= value <= 5):
        raise ValueError(f"gpa: ожидалось 0..5, получено {value!r}")


def validate_student(rec):
    """Проверяет готовую запись. Ничего не меняет, при ошибке ValueError."""
    if not isinstance(rec, dict):
        raise ValueError(f"запись должна быть словарём, получено {rec!r}")
    _check_keys(rec)
    _check_text("fio", rec["fio"])
    _check_birthdate(rec["birthdate"])
    _check_text("group", rec["group"])
    _check_gpa(rec["gpa"])


def make_student(fio, birthdate, group, gpa):
    """Конструктор записи: проверяет данные, gpa превращает в float."""
    if isinstance(fio, str):
        fio = fio.strip()
    if isinstance(group, str):
        group = group.strip()
    rec = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(rec)
    rec["gpa"] = float(gpa)
    return rec


def student_age(rec, today=None):
    """Полных лет на дату today (по умолчанию сегодня)."""
    if today is None:
        today = date.today()
    born = date.fromisoformat(rec["birthdate"])
    years = today.year - born.year
    if (today.month, today.day) < (born.month, born.day):
        years -= 1  
    return years


def _years_word(n):
    """год / года / лет."""
    if n % 100 in (11, 12, 13, 14):
        return "лет"
    if n % 10 == 1:
        return "год"
    if n % 10 in (2, 3, 4):
        return "года"
    return "лет"


def format_student(rec):
    """Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30"""
    words = rec["fio"].split()
    initials = "".join(w[0].upper() + "." for w in words[1:])
    age = student_age(rec)
    return (f"{words[0]} {initials}".strip() + f" ({rec['group']}), {age} {_years_word(age)}, GPA {rec['gpa']:.2f}")


def student_to_dict(rec):
    """Копия записи для сериализации (другой словарь, не тот же)."""
    validate_student(rec)
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": float(rec["gpa"]),
    }


def student_from_dict(d):
    """Запись из словаря: проверка ключей, gpa -> float, валидация."""
    if not isinstance(d, dict):
        raise ValueError(f"запись должна быть словарём, получено {d!r}")
    _check_keys(d)
    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])
