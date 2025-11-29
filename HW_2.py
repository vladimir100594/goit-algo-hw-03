import turtle

def koch_curve(t, order, size):
    """
    Рекурсивна функція для малювання кривої Коха.
    
    Args:
        t (turtle.Turtle): Об'єкт черепашки.
        order (int): Рівень рекурсії (0 - прямий відрізок).
        size (float): Довжина відрізка.
    """
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

def draw_koch_snowflake(order, size=300):
    """
    Малює сніжинку Коха - три криві Коха, з'єднані під кутом 120°.
    
    Args:
        order (int): Рівень рекурсії.
        size (float): Розмір сторони сніжинки.
    """
    window = turtle.Screen()
    window.bgcolor("white")
    window.title("Сніжинка Коха")

    t = turtle.Turtle()
    t.speed(0)
    t.color("blue")
    
    # Позиціонуємо черепашку для малювання рівностороннього трикутника
    t.penup()
    t.goto(-size / 2, size / (2 * 1.732))  # 1.732 ≈ √3
    t.pendown()

    # Малюємо три криві Коха під кутом 120° одна до одної
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)  # Повертаємо на 120° для формування трикутника

    t.hideturtle()
    window.mainloop()

def get_user_order():
    """
    Отримує рівень рекурсії від користувача.
    
    Returns:
        int: Рівень рекурсії (від 0 до 6 для розумного часу виконання).
    """
    while True:
        try:
            order = int(input("Введіть рівень рекурсії (рекомендовано 0-6): "))
            if 0 <= order <= 6:
                return order
            else:
                print("Рівень має бути від 0 до 6.")
        except ValueError:
            print("Будь ласка, введіть ціле число.")

# Головна частина: отримуємо рівень від користувача та малюємо сніжинку
if __name__ == "__main__":
    order = get_user_order()
    draw_koch_snowflake(order)