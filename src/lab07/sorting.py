def bubble_sort(nums):
    """Пузырьковая сортировка"""
    copy = list(nums)
    n = len(copy)
    for i in range(n):
        for j in range(n-1-i):
            if copy[j] > copy[j+1]:
                copy[j], copy[j+1] = copy[j+1], copy[j]
    return copy


def insertion_sort(nums):
    """Сортировка вставками"""
    copy = list(nums)

    for i in range(1, len(copy)):
        key = copy[i]
        j = i - 1

        while j >= 0 and copy[j] > key:
            copy[j + 1] = copy[j]
            j -= 1

        copy[j + 1] = key

    return copy


def selection_sort(nums):
    """Сортировка выбором"""
    copy = list(nums)
    for i in range(len(nums)):
        min_index = i
        for j in range(i+1, len(nums)):
            if copy[j] < copy[min_index]:
                min_index = j

        copy[i], copy[min_index] = copy[min_index], copy[i]
    return copy

