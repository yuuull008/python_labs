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