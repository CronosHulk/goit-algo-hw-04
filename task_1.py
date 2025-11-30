import random
import timeit


def insertion_sort(arr):
    """Сортування вставками"""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr):
    """Сортування злиттям"""
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0

        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1
    return arr


def merge_k_lists(lists):
    """Необов'язкове завдання: об'єднання k відсортованих списків"""
    if not lists:
        return []
    if len(lists) == 1:
        return lists[0]

    mid = len(lists) // 2
    left = merge_k_lists(lists[:mid])
    right = merge_k_lists(lists[mid:])

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    # Порівняння ефективності алгоритмів
    data_sizes = [100, 1000, 5000]
    results = {}

    for size in data_sizes:
        # Генерація різних типів даних
        random_data = [random.randint(0, size) for _ in range(size)]
        sorted_data = sorted(random_data)
        reverse_sorted_data = sorted(random_data, reverse=True)

        datasets = {
            "Random": random_data,
            "Sorted": sorted_data,
            "Reverse Sorted": reverse_sorted_data
        }

        for name, data in datasets.items():
            key = f"Size {size}, {name}"
            results[key] = {
                "Insertion Sort": timeit.timeit(lambda: insertion_sort(data.copy()), number=10),
                "Merge Sort": timeit.timeit(lambda: merge_sort(data.copy()), number=10),
                "Timsort (sorted)": timeit.timeit(lambda: sorted(data.copy()), number=10),
            }

    # Виведення результатів у вигляді таблиці
    print(f"{'| Dataset':<28} | {'Insertion Sort':<18} | {'Merge Sort':<15} | {'Timsort (sorted)':<20} |")
    print(f"|{'-'*28}|{'-'*20}|{'-'*17}|{'-'*22}|")
    for key, times in results.items():
        print(f"| {key:<26} | {times['Insertion Sort']:<18.6f} | {times['Merge Sort']:<15.6f} | {times['Timsort (sorted)']:<20.6f} |")

    # Приклад для необов'язкового завдання
    print("\n--- Необов'язкове завдання ---")
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("Вхідні списки:", lists)
    print("Відсортований список:", merged_list)
