# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки

## Теория

**Стек** работает по принципу LIFO (Last In, First Out): последним пришёл, первым вышел. Добавлять и снимать элементы можно только с одного конца. Стек сделан на `list`, вершина стека — последний элемент.

**Очередь** работает по принципу FIFO (First In, First Out): первым пришёл, первым вышел. Элементы добавляются в конец, а берутся из начала. Очередь сделана на `collections.deque`, потому что он быстро работает с обоими концами.

**Односвязный список** — цепочка узлов. Каждый узел хранит значение `value` и ссылку `next` на следующий узел, у последнего узла `next = None`. Список задаётся ссылкой на первый узел (`head`), пустой список — это `None`. Голова может измениться, поэтому функции возвращают новую голову: `head = ll_prepend(head, x)`.

**Сложность O(...)** показывает, как растёт число операций с ростом данных. O(1) — не зависит от размера, O(n) — растёт пропорционально размеру, O(n²) — при росте данных в 10 раз операций становится примерно в 100 раз больше.


## Сложность операций

| Операция | Сложность |
|---|---|
| Стек: `push`, `pop`, `peek`, `is_empty` | O(1) |
| Очередь на `deque`: `enqueue`, `dequeue`, `peek`, `is_empty` | O(1) |
| Очередь на `list`: `pop(0)` | O(n) |
| `list.insert(0, x)` | O(n) |
| Список: `ll_prepend` | O(1) |
| Список: `ll_append`, `ll_insert`, `ll_remove`, `ll_length` | O(n) |
| Список: `ll_from_list`, `ll_to_list`, `ll_reverse`, `ll_repr` | O(n) |
| Список: доступ по индексу | O(n) |


## Задание А

### structures.py

```python
from collections import deque

def stack_push(st, item):
    '''Добавить элемент на вершину стека'''
    st.append(item)

def stack_pop(st):
    '''Снять верхний элемент стека и вернуть его. Если стек пуст - IndexError'''
    if not st:
        raise IndexError('Стек пуст')
    return st.pop()

def stack_peek(st):
    '''Вернуть верхний элемент без удаления. Для пустого стека возвращает None'''
    if not st:
        return None
    return st[-1]

def stack_is_empty(st) -> bool:
    '''Проверить, пуст ли стек'''
    return not st

def queue_enqueue(q, item):
    '''Добавить элемент в конец очереди'''
    q.append(item)

def queue_dequeue(q):
    '''Взять первый элемент очереди и вернуть его. Если очередь пуста - IndexError'''
    if not q:
        raise IndexError('Очередь пуста')
    return q.popleft()

def queue_peek(q):
    '''Вернуть первый элемент без удаления. Для пустой очереди возвращает None'''
    if not q:
        return None
    return q[0]

def queue_is_empty(q) -> bool:
    '''Проверить, пуста ли очередь'''
    return not q

def is_balanced(s: str) -> bool:
    '''Проверить скобки (), [], {} одним проходом через стек. Другие символы игнорируются'''
    st = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for char in s:
        if char in '([{':
            stack_push(st, char)
        elif char in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[char]:
                return False
    return stack_is_empty(st)

if __name__ == '__main__':
    print('Стек')
    st = []
    stack_push(st, 1)
    stack_push(st, 2)
    stack_push(st, 3)
    print('после push 1, 2, 3:', st)
    print('peek:', stack_peek(st))
    print('pop:', stack_pop(st), '->', st)
    print('is_empty:', stack_is_empty(st))
    print('peek пустого стека:', stack_peek([]))
    try:
        stack_pop([])
    except IndexError as e:
        print('pop пустого стека -> IndexError:', e)
    print('=' * 60)

    print('Очередь')
    q = deque()
    queue_enqueue(q, 'a')
    queue_enqueue(q, 'b')
    queue_enqueue(q, 'c')
    print('после enqueue a, b, c:', list(q))
    print('peek:', queue_peek(q))
    print('dequeue:', queue_dequeue(q), '->', list(q))
    print('is_empty:', queue_is_empty(q))
    print('peek пустой очереди:', queue_peek(deque()))
    try:
        queue_dequeue(deque())
    except IndexError as e:
        print('dequeue пустой очереди -> IndexError:', e)
    print('=' * 60)

    print('Скобки')
    for text in ['([]{})', '([)]', '((', '))', '', 'a*(b)*[c]']:
        print(f'{text!r} -> {is_balanced(text)}')
```

1. **Стек:** это обычный `list`, вершина — последний элемент. `stack_push` добавляет элемент через `append`, `stack_pop` снимает через `pop`, `stack_peek` смотрит на вершину, `stack_is_empty` проверяет пустоту. Создаётся так: `st = []`.

2. **Пустой стек:** `stack_pop` вызывает `IndexError('Стек пуст')`, а `stack_peek` возвращает `None`.

3. **Очередь:** это `deque`, начало очереди — левый край. `queue_enqueue` добавляет через `append`, `queue_dequeue` берёт через `popleft`, `queue_peek` смотрит на первый элемент, `queue_is_empty` проверяет пустоту. Создаётся так: `q = deque()`.

4. **Пустая очередь:** `queue_dequeue` вызывает `IndexError('Очередь пуста')`, а `queue_peek` возвращает `None`.

5. **`is_balanced(s)`:** проверяет скобки `()`, `[]`, `{}` за один проход. Открывающая скобка кладётся на стек. Для закрывающей берём вершину и сравниваем её пару: если стек пуст или пара не подходит, ответ `False`. Другие символы пропускаются. В конце стек должен быть пустым.

Запуск: `python -m src.lab10.structures`

![Скрин 1](../../images/lab10/img01.PNG)


## Задание В

### linked_list.py

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ll_prepend(head, value):
    '''Добавить узел в начало (O(1)) и вернуть новую голову'''
    return Node(value, head)

def ll_from_list(values):
    '''Собрать связный список из обычного списка с сохранением порядка. O(n)'''
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head

def ll_to_list(head):
    '''Вернуть значения узлов от головы к хвосту обычным списком. O(n)'''
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values

def ll_length(head):
    '''Количество узлов, проходом от головы. O(n)'''
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count

def ll_append(head, value):
    '''Добавить элемент в конец (проходом от головы, O(n)) и вернуть голову'''
    new_node = Node(value)
    if head is None:
        return new_node
    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head

def ll_insert(head, idx, value):
    '''Вставить элемент так, чтобы он оказался на позиции idx, и вернуть голову.
    Индекс от 0 до длины списка, иначе IndexError. O(n)
    '''
    if idx < 0 or idx > ll_length(head):
        raise IndexError(f'Индекс {idx} вне диапазона для списка длины {ll_length(head)}')
    if idx == 0:
        return ll_prepend(head, value)
    current = head
    for _ in range(idx - 1):
        current = current.next
    current.next = Node(value, current.next)
    return head

def ll_remove(head, value):
    '''Удалить первое вхождение value и вернуть голову. Если значения нет - ValueError'''
    if head is None:
        raise ValueError(f'Значение {value} не найдено: список пуст')
    if head.value == value:
        return head.next
    current = head
    while current.next is not None:
        if current.next.value == value:
            current.next = current.next.next  # перешагнуть через удаляемый узел
            return head
        current = current.next
    raise ValueError(f'Значение {value} не найдено')

def ll_reverse(head):
    '''Развернуть список на месте (без копий) и вернуть новую голову'''
    prev = None      
    cur = head      
    while cur is not None:
        nxt = cur.next      
        cur.next = prev   
        prev = cur
        cur = nxt
    return prev

def ll_repr(head):
    '''Строка вида [1] -> [2] -> [3] -> None; для пустого списка - None'''
    parts = []
    cur = head
    while cur is not None:
        parts.append(f'[{cur.value}]')
        cur = cur.next
    parts.append('None')
    return ' -> '.join(parts)

if __name__ == '__main__':
    print('Связный список')
    head = ll_from_list([1, 2, 3])
    print('from_list:', ll_repr(head))
    print('to_list:', ll_to_list(head), 'длина:', ll_length(head))
    head = ll_prepend(head, 0)
    print('prepend 0:', ll_repr(head))
    head = ll_append(head, 4)
    print('append 4:', ll_repr(head))
    head = ll_insert(head, 2, 99)
    print('insert(2, 99):', ll_repr(head))
    head = ll_remove(head, 99)
    print('remove 99:', ll_repr(head))
    head = ll_remove(head, 0)
    print('remove 0 (голова):', ll_repr(head))
    print('=' * 60)

    print('ll_reverse')
    head = ll_from_list([1, 2, 3, 4])
    print('до:   ', ll_repr(head))
    head = ll_reverse(head)
    print('после:', ll_repr(head))
    print('=' * 60)

    print('Ошибки и пустой список')
    try:
        ll_remove(head, 100)
    except ValueError as e:
        print('ValueError:', e)
    try:
        ll_insert(head, 10, 5)
    except IndexError as e:
        print('IndexError:', e)
    print('пустой список:', ll_repr(None), '|', ll_repr(ll_from_list([])))
```

1. **`Node`:** узел списка. В нём только `__init__` и два поля: `value` (значение) и `next` (следующий узел или `None`).

2. **`ll_prepend`:** создаёт новый узел, который указывает на старую голову, и возвращает его как новую голову. Работает за O(1).

3. **`ll_from_list`:** идёт по обычному списку с конца и добавляет каждый элемент в начало, поэтому порядок сохраняется. Для `[]` возвращает `None`.

4. **`ll_to_list`, `ll_length`:** идут от головы по ссылкам `next` до `None`. Первая собирает значения в `list`, вторая считает узлы.

5. **`ll_append`:** если список пуст, возвращает новый узел. Иначе доходит до последнего узла и привязывает новый к нему.

6. **`ll_insert`:** проверяет, что индекс от 0 до длины списка, иначе `IndexError`. Если индекс 0, то это `ll_prepend`. Иначе доходит до узла перед нужным местом и вставляет новый узел.

7. **`ll_remove`:** удаляет первое вхождение значения. Если это голова, возвращает `head.next`. Иначе перекидывает ссылку предыдущего узла через удаляемый. Если значения нет, вызывает `ValueError`.

8. **`ll_reverse`:** разворачивает список на месте тремя ссылками `prev`, `cur`, `nxt`: на каждом шаге ссылка `cur.next` разворачивается назад. Значения не копируются. Возвращает новую голову.

9. **`ll_repr`:** строка вида `[1] -> [2] -> [3] -> None`. Для пустого списка получится `None`.

Запуск: `python -m src.lab10.linked_list`

![Скрин 2](../../images/lab10/img02.PNG)


## Задание С

### bench.py

```python
import timeit
from collections import deque

from src.lab04.io_txt_csv import ensure_parent_dir, write_csv
from src.lab10.linked_list import ll_prepend

SIZES = (10_000, 100_000)

def bench_queue(n: int) -> tuple[float, float]:
    '''Измерить n удалений из начала list и deque'''
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_deque

def bench_prepend(n: int) -> tuple[float, float]:
    '''Измерить n вставок в начало list и связного списка'''
    def fill_list():
        lst = []
        for i in range(n):
            lst.insert(0, i)

    def fill_linked_list():
        head = None
        for i in range(n):
            head = ll_prepend(head, i)

    t_list = timeit.timeit(fill_list, number=1)
    t_ll = timeit.timeit(fill_linked_list, number=1)
    return t_list, t_ll

def main() -> None:
    '''Сравниваем структуры, печатаем таблицу и сохраняем CSV'''
    rows = []
    for n in SIZES:
        for operation, fn in (('queue', bench_queue), ('prepend', bench_prepend)):
            t_list, t_other = fn(n)
            ratio = t_list / t_other
            rows.append((operation, n, f'{t_list:.6f}', f'{t_other:.6f}', f'{ratio:.2f}'))

    print(f"{'operation':<12} {'n':<8} {'list, c':<12} {'deque/ll, c':<14} {'во сколько раз':<16}")
    print('-' * 64)
    for operation, n, t_list, t_other, ratio in rows:
        print(f'{operation:<12} {n:<8} {t_list:<12} {t_other:<14} {ratio:<16}')

    ensure_parent_dir('data/lab10/bench.csv')
    write_csv(rows, 'data/lab10/bench.csv', header=('operation', 'n', 'list_seconds', 'deque_or_ll_seconds', 'ratio'))

if __name__ == '__main__':
    main()
```

1. **`bench_queue(n)`:** замеряет `n` удалений из начала: `list.pop(0)` и `deque.popleft()`. Данные создаются до замера.

2. **`bench_prepend(n)`:** замеряет `n` вставок в начало: `list.insert(0, i)` и `ll_prepend`. Каждая вставка делается в цикле внутри отдельной функции, замер через `timeit` с `number=1`.

3. **`main()`:** запускает оба замера для `n = 10 000` и `n = 100 000`, считает во сколько раз `list` медленнее, печатает таблицу и сохраняет её в `data/lab10/bench.csv` через `write_csv` из ЛР4.

Запуск: `python -m src.lab10.bench`

### Результат:

![Скрин 3](../../images/lab10/img03.PNG)


## Выводы по бенчмаркам

**Очередь.** `deque` быстрее `list`, и с ростом `n` разница увеличивается. `list` хранит элементы подряд, поэтому после `pop(0)` все остальные элементы сдвигаются на одно место, и одна операция занимает O(n). У `deque.popleft()` сдвига нет, это O(1).

**Вставка в начало.** Связный список быстрее `list`. `list.insert(0, x)` сдвигает все элементы вправо, это O(n). `ll_prepend` только создаёт один узел и ставит его перед головой, это O(1) и не зависит от длины списка.