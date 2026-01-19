import sys


def circular_path(n, m):
    """
    Генерирует путь кругового массива длинны n
    с шагом m
    """
    path = []
    current_el = 1

    while True:
        path.append(current_el)
        # Так как массив начинается с 1, используем % n or n, чтобы исключить % n = 0
        next_el = (current_el + m - 1) % n or n

        if next_el == 1:
            break

        current_el = next_el
    return path


if __name__ == "__main__":
    if len(sys.argv) == 5:
        n1, m1, n2, m2 = map(int, sys.argv[1:])
        result_path = circular_path(n1, m1) + circular_path(n2, m2)
        print(''.join(map(str, result_path)))

    else:
        print("Запуск: python task1.py <n1 m1 n2 m2>")
