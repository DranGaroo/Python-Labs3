# Без использования рекурсии.
def get_sequence_iterative(n):
    if n == 1: return 1.0, 1.0
    
    a1, b1 = 1.0, 1.0

    for k in range(2, n + 1):
        ak = 0.5 * ((b1 ** 0.5) + (0.5 * (a1 ** 0.5)))
        bk = (1.5 * (b1 ** 0.5)) + (0.5 * (a1 ** 2))
        a1, b1 = ak, bk
    return a1, b1

# Проверка:
print("\nПоследовательность ak и bk (итеративный вариант):")
for n in range(1, 6):
    ak, bk = get_sequence_iterative(n)
    print(f"a({n}) = {ak:.6f}, b({n}) = {bk:.6f}")
    
# С использованием рекурсии.
def get_sequence_recursive(n):
    if n == 1: return 1.0, 1.0
    
    a1, b1 = get_sequence_recursive(n - 1)
    ak = 0.5 * ((b1 ** 0.5) + (0.5 * (a1 ** 0.5)))
    bk = (1.5 * (b1 ** 0.5)) + (0.5 * (a1 ** 2))
    
    return ak, bk

# Проверка работы рекурсивной функции
print("\nПоследовательность ak и bk (рекурсивный вариант):")
for n in range(1, 6):
    ak, bk = get_sequence_recursive(n)
    print(f"a({n}) = {ak:.6f}, b({n}) = {bk:.6f}")
