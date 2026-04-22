# Без использования рекурсии.
def sum_nested_iterative(nested_list):
    stack = nested_list[:]
    total = 0

    while stack:
        item = stack.pop()
        if isinstance(item, list):
            stack.extend(item)
        else:
            total += item

    return total

# Проверка:
print('\nИтеративный вариант:\n', 'sum_nested([1, [2, [3, 4, [5]]]])\n', sum_nested_iterative([1, [2, [3, 4, [5]]]]))

# С использованием рекурсии.
def sum_nested_recursive(nested_list):
    total = 0
    for item in nested_list:
        if isinstance(item, list):
            total += sum_nested_recursive(item)
        else:
            total += item
    return total

# Проверка:
print('\nРекурсивный вариант:\n', 'sum_nested([1, [2, [3, 4, [5]]]])\n', sum_nested_recursive([1, [2, [3, 4, [5]]]]))
