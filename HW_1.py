
import shutil
import argparse
from pathlib import Path


def parse_arguments():
    """
    Парсинг аргументів командного рядка.
    
    Returns:
        argparse.Namespace: Об'єкт з аргументами source_dir та dest_dir
    """
    parser = argparse.ArgumentParser(
        description='Рекурсивно копіює файли з вихідної директорії та сортує їх за розширенням'
    )
    parser.add_argument(
        'source_dir',
        type=str,
        help='Шлях до вихідної директорії'
    )
    parser.add_argument(
        'dest_dir',
        type=str,
        nargs='?',
        default='dist',
        help='Шлях до директорії призначення (за замовчуванням: dist)'
    )
    
    return parser.parse_args()


def copy_file_by_extension(file_path, dest_dir):
    """
    Копіює файл у піддиректорію на основі його розширення.
    
    Args:
        file_path (Path): Шлях до файлу
        dest_dir (Path): Базова директорія призначення
    """
    try:
        # Отримуємо розширення файлу (без крапки)
        extension = file_path.suffix[1:] if file_path.suffix else 'no_extension'
        
        # Створюємо шлях до піддиректорії на основі розширення
        target_dir = dest_dir / extension
        
        # Створюємо піддиректорію, якщо вона не існує
        target_dir.mkdir(parents=True, exist_ok=True)
        
        # Формуємо повний шлях до файлу призначення
        target_file = target_dir / file_path.name
        
        # Якщо файл з таким ім'ям вже існує, додаємо номер
        counter = 1
        original_name = target_file.stem
        while target_file.exists():
            target_file = target_dir / f"{original_name}_{counter}{file_path.suffix}"
            counter += 1
        
        # Копіюємо файл
        shutil.copy2(file_path, target_file)
        print(f"Скопійовано: {file_path} -> {target_file}")
        
    except PermissionError:
        print(f"Помилка доступу до файлу: {file_path}")
    except Exception as e:
        print(f"Помилка при копіюванні файлу {file_path}: {e}")


def process_directory(source_dir, dest_dir):
    """
    Рекурсивно обробляє директорію, копіюючи всі файли.
    
    Args:
        source_dir (Path): Шлях до вихідної директорії
        dest_dir (Path): Шлях до директорії призначення
    """
    try:
        # Перебираємо всі елементи у директорії
        for item in source_dir.iterdir():
            try:
                if item.is_dir():
                    # Якщо елемент є директорією, викликаємо функцію рекурсивно
                    print(f"Обробка директорії: {item}")
                    process_directory(item, dest_dir)
                elif item.is_file():
                    # Якщо елемент є файлом, копіюємо його
                    copy_file_by_extension(item, dest_dir)
            except PermissionError:
                print(f"Немає доступу до: {item}")
            except Exception as e:
                print(f"Помилка при обробці {item}: {e}")
                
    except PermissionError:
        print(f"Немає доступу до директорії: {source_dir}")
    except Exception as e:
        print(f"Помилка при обробці директорії {source_dir}: {e}")


def main():
    """
    Головна функція програми.
    """
    # Парсимо аргументи
    args = parse_arguments()
    
    # Конвертуємо шляхи в об'єкти Path
    source_path = Path(args.source_dir)
    dest_path = Path(args.dest_dir)
    
    # Перевіряємо, чи існує вихідна директорія
    if not source_path.exists():
        print(f"Помилка: Вихідна директорія '{source_path}' не існує!")
        return
    
    if not source_path.is_dir():
        print(f"Помилка: '{source_path}' не є директорією!")
        return
    
    # Створюємо директорію призначення, якщо вона не існує
    try:
        dest_path.mkdir(parents=True, exist_ok=True)
        print(f"Директорія призначення: {dest_path.absolute()}")
    except Exception as e:
        print(f"Помилка при створенні директорії призначення: {e}")
        return
    
    # Запускаємо процес копіювання
    print(f"\nПочинаємо копіювання з '{source_path}' до '{dest_path}'...\n")
    process_directory(source_path, dest_path)
    print("\nКопіювання завершено!")


if __name__ == "__main__":
    main()
