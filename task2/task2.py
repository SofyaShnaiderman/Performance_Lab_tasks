import sys


def point_position(x_0, y_0, a, b, x, y):
    """
    Определяет положение точки относительно эллипса
    с помощью канонического уравнения эллипса:
    x^2/a^2 + y^2/b^2 = 1
    Если левая часть
    = 1 - точка лежит на окружности (возвращяет 0)
    < 1 - точка внутри (возвращяет 1)
    > 1 - точка снаружи (возвращяет 2)
    """

    s = ((x - x_0)**2) / (a**2) + ((y - y_0)**2) / (b**2)

    if s > 1:
        return 2
    elif s < 1:
        return 1
    else:
        return 0


if __name__ == "__main__":
    if len(sys.argv) == 3:
        with open(sys.argv[1], 'r') as f:
            lines = f.readlines()

        x_center, y_center = map(float, lines[0].split())
        x_radius, y_radius = map(float, lines[1].split())

        with open(sys.argv[2], 'r') as f:
            # Преобразуем набор координат точек из файл в кортеж
            points_coordinates = [tuple(map(float, line.split())) for line in f if line.strip()]

        for x_point, y_point in points_coordinates:
            print(point_position(x_center, y_center, x_radius, y_radius, x_point, y_point))

    else:
        print("Запуск: python task2.py <файл_1> <файл_2>")
