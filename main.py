class Stack:


    def __init__(self):
        # Внутренний список для хранения элементов
        self._items = []

    def is_empty(self):
        """Проверка стека на пустоту. Возвращает True или False."""
        return len(self._items) == 0

    def push(self, item):
        """Добавляет новый элемент на вершину стека. Ничего не возвращает."""
        self._items.append(item)

    def pop(self):
        """Удаляет верхний элемент стека и возвращает его. Стек изменяется."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Возвращает верхний элемент стека, но не удаляет его. Стек не меняется."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def size(self):
        """Возвращает количество элементов в стеке."""
        return len(self._items)

    def __str__(self):
        """Для удобного вывода стека."""
        return f"Stack({self._items})"


# ============================================================
# ЗАДАНИЕ 2: Проверка сбалансированности скобок
# ============================================================

def check_brackets(string: str) -> str:
    """
    Проверяет, сбалансированы ли скобки в строке.

    Алгоритм:
    1. Идём по строке слева направо
    2. Встретили открывающую скобку — кладём в стек
    3. Встретили закрывающую — снимаем верхнюю из стека и проверяем пару
    4. В конце стек должен быть пуст

    Возвращает: 'Сбалансированно' или 'Несбалансированно'
    """
    # Словарь соответствия: закрывающая → открывающая
    pairs = {')': '(', ']': '[', '}': '{'}

    # Множество открывающих скобок для быстрой проверки
    opening = set(pairs.values())

    stack = Stack()

    for char in string:
        # Если символ — открывающая скобка, кладём в стек
        if char in opening:
            stack.push(char)

        # Если символ — закрывающая скобка
        elif char in pairs:
            # Если стек пуст — некому соответствовать закрывающей скобке
            if stack.is_empty():
                return "Несбалансированно"

            # Снимаем верхний элемент и проверяем, что это правильная пара
            top = stack.pop()
            if pairs[char] != top:
                return "Несбалансированно"

    # В конце стек должен быть пуст (все скобки закрылись)
    if stack.is_empty():
        return "Сбалансированно"
    else:
        return "Несбалансированно"


# ============================================================
# ТЕСТЫ
# ============================================================

def test_stack():
    """Тесты для класса Stack"""
    print("=" * 50)
    print("ТЕСТЫ КЛАССА STACK")
    print("=" * 50)

    stack = Stack()

    # Тест is_empty на пустом стеке
    assert stack.is_empty() == True, "Новый стек должен быть пустым"
    assert stack.size() == 0
    print("✅ is_empty() на пустом стеке — OK")

    # Тест push
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert stack.size() == 3
    print(f"✅ push(1), push(2), push(3) — OK, размер = {stack.size()}")

    # Тест peek (не удаляет элемент)
    assert stack.peek() == 3, "peek должен вернуть верхний элемент"
    assert stack.size() == 3, "peek не должен изменять размер стека"
    print(f"✅ peek() = {stack.peek()}, размер не изменился — OK")

    # Тест pop (удаляет элемент)
    assert stack.pop() == 3, "pop должен вернуть верхний элемент"
    assert stack.size() == 2
    print(f"✅ pop() = 3, размер = {stack.size()} — OK")

    assert stack.pop() == 2
    assert stack.pop() == 1
    assert stack.is_empty() == True
    print("✅ Все элементы извлечены, стек пуст — OK")

    # Тест на ошибку при pop из пустого стека
    try:
        stack.pop()
        print("❌ Ошибка: pop из пустого стека не вызвал исключение")
    except IndexError:
        print("✅ pop() из пустого стека вызывает IndexError — OK")

    print()


def test_brackets():
    """Тесты для проверки сбалансированности скобок"""
    print("=" * 50)
    print("ТЕСТЫ СБАЛАНСИРОВАННОСТИ СКОБОК")
    print("=" * 50)

    # Сбалансированные последовательности
    balanced = [
        "(((([{}]))))",
        "[([])((([[[]]])))]{()}",
        "{{[()]}}",
        "()[]{}",
        "",  # пустая строка — тоже сбалансирована
    ]

    print("\n🟢 Сбалансированные:")
    for s in balanced:
        result = check_brackets(s)
        assert result == "Сбалансированно", f"Ошибка: '{s}' → {result}"
        print(f"   ✅ '{s}' → {result}")

    # Несбалансированные последовательности
    unbalanced = [
        "}{}",
        "{{[(])]}}",
        "[[{())}]",
        "(",  # незакрытая открывающая
        ")",  # лишняя закрывающая
        "(()",  # не хватает закрывающей
        "({)}",  # неправильная вложенность
    ]

    print("\n🔴 Несбалансированные:")
    for s in unbalanced:
        result = check_brackets(s)
        assert result == "Несбалансированно", f"Ошибка: '{s}' → {result}"
        print(f"   ❌ '{s}' → {result}")

    print()


# ============================================================
# ИНТЕРАКТИВНЫЙ РЕЖИМ
# ============================================================

def interactive_mode():
    """Позволяет пользователю вводить строки для проверки"""
    print("=" * 50)
    print("ИНТЕРАКТИВНАЯ ПРОВЕРКА СКОБОК")
    print("=" * 50)
    print("Введите строку со скобками (или 'exit' для выхода):\n")

    while True:
        user_input = input("> ").strip()

        if user_input.lower() == 'exit':
            print("Выход из программы.")
            break

        if not user_input:
            print("Строка пустая — считаем сбалансированной.\n")
            continue

        result = check_brackets(user_input)
        print(f"   → {result}\n")


# ============================================================
# ТОЧКА ВХОДА
# ============================================================

if __name__ == '__main__':
    test_stack()
    test_brackets()
    interactive_mode()