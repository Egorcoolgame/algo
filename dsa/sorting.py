"""Сортировка пузырьком и быстрая сортировка, возвращают новый список."""

import random


def _identity(x):
    return x


def bubble_sort(items, key=None):
    """Сортировка пузырьком, O(n^2), устойчивая."""
    key = key or _identity
    result = list(items)
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if key(result[j + 1]) < key(result[j]):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def quick_sort(items, key=None):
    """Быстрая сортировка со случайным опорным элементом, O(n log n) в среднем."""
    key = key or _identity
    result = list(items)
    _quick_sort(result, 0, len(result) - 1, key)
    return result


def _quick_sort(a, lo, hi, key):
    while lo < hi:
        pivot = key(a[random.randint(lo, hi)])
        lt, i, gt = lo, lo, hi
        while i <= gt:
            k = key(a[i])
            if k < pivot:
                a[lt], a[i] = a[i], a[lt]
                lt += 1
                i += 1
            elif pivot < k:
                a[i], a[gt] = a[gt], a[i]
                gt -= 1
            else:
                i += 1
        if lt - lo < hi - gt:
            _quick_sort(a, lo, lt - 1, key)
            lo = gt + 1
        else:
            _quick_sort(a, gt + 1, hi, key)
            hi = lt - 1
