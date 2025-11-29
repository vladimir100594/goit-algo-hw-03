def hanoi(n, from_rod, to_rod, aux_rod, state, steps):
    """
    Рекурсивна функція для вирішення задачі Ханойської вежі.
    
    Args:
        n (int): Кількість дисків для переміщення.
        from_rod (str): Стрижень, з якого переміщуємо.
        to_rod (str): Стрижень, на який переміщуємо.
        aux_rod (str): Допоміжний стрижень.
        state (dict): Поточний стан стрижнів.
        steps (list): Список для запису кроків.
    """
    if n == 1:
        # Переміщуємо один диск
        disk = state[from_rod].pop()
        state[to_rod].append(disk)
        steps.append(f"Перемістити диск з {from_rod} на {to_rod}: {disk}")
        print(f"Проміжний стан: {state}")
    else:
        # Переміщуємо n-1 дисків на допоміжний стрижень
        hanoi(n - 1, from_rod, aux_rod, to_rod, state, steps)
        # Переміщуємо найбільший диск на цільовий стрижень
        hanoi(1, from_rod, to_rod, aux_rod, state, steps)
        # Переміщуємо n-1 дисків з допоміжного на цільовий стрижень
        hanoi(n - 1, aux_rod, to_rod, from_rod, state, steps)


def main():
    """
    Головна функція програми.
    """
    # Отримуємо кількість дисків від користувача
    try:
        n = int(input("Введіть кількість дисків (n): "))
        if n <= 0:
            print("Кількість дисків має бути додатною.")
            return
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return
    
    # Ініціалізуємо стан стрижнів
    state = {
        'A': list(range(n, 0, -1)),  # Диски від найбільшого до найменшого
        'B': [],
        'C': []
    }
    
    # Список для кроків
    steps = []
    
    # Виводимо початковий стан
    print(f"Початковий стан: {state}")
    
    # Виконуємо переміщення
    hanoi(n, 'A', 'C', 'B', state, steps)
    
    # Виводимо кінцевий стан
    print(f"Кінцевий стан: {state}")


if __name__ == "__main__":
    main()
