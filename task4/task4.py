import sys

if __name__ == "__main__":
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f:
            nums = [int(line.strip()) for line in f if line.strip()]
    else:
        print("Запуск: python task4.py <файл>")

    if nums:
        nums.sort()
        n = len(nums)

        # Чтобы за минимальное количество шагов привести все элементы массива к одному числу,
        # необходимо найти такой элемент массива, что разница между ним и каждым элементом массива будет минимальна.
        # Таким элементом является медиана.
        if n % 2 == 1:
            median = nums[n // 2]
        else:
            median = nums[n // 2 - 1]

        moves = sum(abs(num - median) for num in nums)

        if moves <= 20:
            print(moves)

        else:
            print("20 ходов недостаточно для приведения всех элементов массива к одному числу")

    else:
        print("0")
