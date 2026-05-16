# Завдання 2.
# Написати програму на Python, яка використовує рекурсію 
# для створення фракталу «сніжинка Коха». 
# Користувач повинен мати можливість вказати рівень рекурсії.

import turtle

# Рекурсія для малювання 1єї лініїсніжинки Коха
def koch_line(length, level):
    # Якщо рівень рекурсії 0 — малюється пряма лінія
    if level == 0:
        turtle.forward(length)
        return
    # Ділимо лінію на 3 частини
    length /= 3
    # Малюємо першу частину
    koch_line(length, level - 1)
    # Ліворуч на 60°
    turtle.left(60)
    koch_line(length, level - 1)
    # Праворуч на 120°
    turtle.right(120)
    koch_line(length, level - 1)
    # Назад на 60°
    turtle.left(60)
    koch_line(length, level - 1)
# Малювання сніжинки
def koch_snowflake(length, level):
    for _ in range(3):  # три сторони трикутника
        koch_line(length, level)
        turtle.right(120)
def main():
    level = int(input("Введіть рівень рекурсії (0–6): "))
    turtle.speed(0)  # максимальна швидкість
    turtle.penup()
    turtle.goto(-200, 100)
    turtle.pendown()
    koch_snowflake(400, level)
    turtle.done()
if __name__ == "__main__":
    main()