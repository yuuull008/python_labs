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