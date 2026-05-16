# Завдання 3. 
# Порівняти алгоритми сортування: злиттям, вставками, Timsort за часом виконання.
# Проаналізувати, підтвердити емпіричними даними, отриманими тестуванням.
# Емпірично перевірити теоретичні оцінки складності алгоритмів. 
# Використати timeit для заміру часу виконання алгоритмів.

import random
import timeit

# Сортування вставками
def insertion_sort(arr):
    # Проходимо по масиву
    for i in range(1, len(arr)):
        key = arr[i]  # елемент, який вставляємо
        j = i - 1
        # Зсуваємо елементи праворуч, поки не знайдемо місце для key
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
# Сортування злиттям
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    # Ділимо масив на дві частини
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    # Зливаємо дві частини
    return merge(left, right)
def merge(left, right):
    result = []
    i = j = 0
    # Порівнюємо елементи двох масивів
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Додаємо залишки
    result.extend(left[i:])
    result.extend(right[j:])
    return result
# Тестування
def test_algorithms():
    sizes = [1000, 5000, 10000]
    for size in sizes:
        print(f"\nТест для масиву розміру {size}")
        data = [random.randint(0, 100000) for _ in range(size)]
        # Копії масиву для тесту
        arr1 = data.copy()
        arr2 = data.copy()
        arr3 = data.copy()
        # Вимірюємо час
        t_insertion = timeit.timeit(lambda: insertion_sort(arr1), number=1)
        t_merge = timeit.timeit(lambda: merge_sort(arr2), number=1)
        t_timsort = timeit.timeit(lambda: sorted(arr3), number=1)
        print(f"Сортування вставками: {t_insertion:.5f} сек")
        print(f"Сортування злиттям:   {t_merge:.5f} сек")
        print(f"Timsort (sorted):     {t_timsort:.5f} сек")
if __name__ == "__main__":
    test_algorithms()