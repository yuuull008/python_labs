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