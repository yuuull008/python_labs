# ЛР8. Модель данных без классов: запись Student как словарь, валидация и сериализация

## Задание A. models.py

```python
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
        years -= 1  # день рождения в этом году ещё не был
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
    return (f"{words[0]} {initials}".strip()
            + f" ({rec['group']}), {age} {_years_word(age)}, GPA {rec['gpa']:.2f}")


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
```

### Структура записи Student
Словарь с фиксированным набором ключей из `STUDENT_FIELDS`:

| Поле | Тип | Описание |
|---|---|---|
| `fio` | str | ФИО, непустая строка |
| `birthdate` | str | дата `YYYY-MM-DD`, существует и не в будущем |
| `group` | str | группа, например `БИВТ-26-6-1`, непустая строка |
| `gpa` | float | средний балл 0…5 (`int` приводится к `float`) |

Пример: `{"fio": "Иванов Иван Иванович", "birthdate": "2007-05-14", "group": "БИВТ-26-6-1", "gpa": 4.3}`

### Логика функций
1. **`_check_keys`, `_check_text`, `_check_birthdate`, `_check_gpa`** проверяют каждая своё правило и при ошибке делают `ValueError` с сообщением «поле: что ожидалось, что получено». Правила написаны один раз и используются и в конструкторе, и в `validate_student`.
   - Дата: сначала проверяется вид строки (длина 10, дефисы на своих местах), потому что `date.fromisoformat` в новых версиях Python принимает и `20070514`. Затем `date.fromisoformat` проверяет, что такой день есть в календаре: `2003-02-30` отклоняется. Одной проверки формата для этого мало. Последней идёт проверка, что дата не в будущем.
   - `gpa`: `bool` является подклассом `int` (`0 <= True <= 5` истинно), поэтому тип проверяется точно: `type(value) in (int, float)`. Диапазон записан прямо, поэтому `nan` не проходит.
2. **`validate_student`** проверяет готовый словарь: сначала набор ключей (ровно `STUDENT_FIELDS`, ничего лишнего и ничего пропущенного), затем значения полей. Запись не меняет.
3. **`make_student`** убирает пробелы у `fio` и `group`, собирает словарь, проверяет его через `validate_student` и приводит `gpa` к `float`.
4. **`student_age`** считает разность годов и вычитает 1, если день рождения в этом году ещё не наступил. Параметр `today` позволяет проверять функцию на фиксированной дате.
5. **`format_student`** формирует строку `Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30`. Инициалы берутся из имени и отчества, слово «год / года / лет» подбирает `_years_word`, `gpa` выводится с двумя знаками.
6. **`student_to_dict`** проверяет запись и возвращает её **копию** (новый словарь, а не тот же объект).
7. **`student_from_dict`** проверяет, что на входе словарь с ровно нужными ключами, и создаёт запись через `make_student`: со всеми проверками и приведением `gpa` к `float`.
8. **Нет `class`:** используются только словари и функции.

## Задание B. serialize.py

```python
import json
from pathlib import Path

from .models import format_student, student_from_dict, student_to_dict


def students_to_json(students: list, path) -> None:
    """Сохраняет список записей в JSON-массив."""
    data = [student_to_dict(s) for s in students]
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)  # создать папки, если их нет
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
    # python -m src.lab08.serialize  (из корня репозитория)
    base = Path("data/lab08")
    students = students_from_json(base / "students_input.json")
    for s in students:
        print(format_student(s))
    students_to_json(students, base / "students_output.json")
    print(f"Записано: {len(students)}")
```

### Логика функций
1. **`students_to_json`** превращает каждую запись в копию через `student_to_dict` (заодно она проверяется), создаёт папку для файла при необходимости и записывает JSON-массив с `ensure_ascii=False` и `indent=2`.
2. **`students_from_json`** читает JSON-массив и пропускает каждую запись через `student_from_dict`. Если файла нет, будет `FileNotFoundError`, если в файле не массив, то `ValueError`.

### Политика обработки битых записей
Выбрана **strict**: первая же битая запись останавливает чтение, `ValueError` содержит номер записи (с 1) и причину. Программа, которая молча продолжает работать с неверными данными, хуже программы, которая упала.

## Примеры запуска

Примеры вызова функций из models.py:

![Примеры вызова функций из models.py](../../images/lab08/img06.PNG)

Корректные записи туда-обратно: (`python -m src.lab08.serialize`)

![Корректные записи туда-обратно (вывод в консоль)](../../images/lab08/img01.PNG)

До преобразования (data/lab08/students_input.json)

![До преобразования (data/lab08/students_input.json)](../../images/lab08/img02.PNG)

После преобразования (data/lab08/students_output.json)

![После преобразования (data/lab08/students_output.json)](../../images/lab08/img03.PNG)


Запись с неверной датой (2003-02-30): (`python -c "from src.lab08.serialize import students_from_json; students_from_json('data/lab08/students_bad.json')"`)

![Запись с неверной датой](../../images/lab08/img04.PNG)

Запись с gpa = 7: (`python -c "from src.lab08.models import make_student; make_student('Иванов Иван Иванович', '2007-05-14', 'БИВТ-26-6-1', 7)"`)

![Запись с gpa = 7](../../images/lab08/img05.PNG)

В students_bad.json шесть записей: две корректные и четыре битые (№2: дата 2003-02-30; №3: gpa = 7; №4: нет ключа gpa; №5: gpa строкой "4.5"). Политика strict останавливается на первой битой записи (№2).