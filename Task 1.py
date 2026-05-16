# Завдання 1. 
# Написати програму на Python, яка рекурсивно копіює файли
# у вихідній директорії, переміщає їх до нової директорії та сортує
# в піддиректорії, назви яких базуються на розширенні файлів.

import os
import shutil
import argparse

# Створюємо піддерикторії за розширенням
def create_extension_folder(dest_dir, extension):
    # Якщо файл без розширення — кладемо в папку "no_extension"
    if not extension:
        extension = "no_extension"
    # Створюємо шлях до піддиректорії
    folder_path = os.path.join(dest_dir, extension)
    # Якщо такої папки ще немає — створюємо
    os.makedirs(folder_path, exist_ok=True)
    return folder_path
# Рекурсія обходу директорій
def recursive_copy(src_dir, dest_dir):
    # Перебираємо елементи у директорії
    for item in os.listdir(src_dir):
        item_path = os.path.join(src_dir, item)
        # Якщо елемент директорія — викликаємо рекурсію
        if os.path.isdir(item_path):
            recursive_copy(item_path, dest_dir)
        # Якщо це файл — копіюємо
        else:
            try:
                # Отримуємо розширення файлу
                _, extension = os.path.splitext(item)
                extension = extension.replace(".", "")  # прибираємо крапку
                # Створюємо папку для цього типу файлів
                folder = create_extension_folder(dest_dir, extension)
                # Формуємо шлях призначення
                dest_path = os.path.join(folder, item)
                # Копіюємо файл
                shutil.copy2(item_path, dest_path)
                print(f"Скопійовано: {item_path} → {dest_path}")
            except Exception as e:
                # Якщо помилка — виводимо її
                print(f"Помилка копіювання {item_path}: {e}")

def main():
    parser = argparse.ArgumentParser(description="Рекурсивне копіювання та сортування файлів")
    parser.add_argument("src", help="Шлях до вихідної директорії")
    parser.add_argument("dest", nargs="?", default="dist", help="Шлях до директорії призначення (dist)")
    args = parser.parse_args()
    src_dir = args.src
    dest_dir = args.dest
    # Створюємо директорію призначення, якщо її немає
    os.makedirs(dest_dir, exist_ok=True)
    # Запускаємо рекурсивне копіювання
    recursive_copy(src_dir, dest_dir)
    print("\nФайли скопійовано та розсортовано.")
if __name__ == "__main__":
    main()