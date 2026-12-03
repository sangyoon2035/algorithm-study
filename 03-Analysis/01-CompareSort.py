import random
import time


# Selection Sort
"""
Selection Sort
핵심 아이디어: 가장 작은 값을 찾아 앞쪽부터 배치한다.
시간복잡도: O(n^2)
"""

def selection_sort(arr):
    n = len(arr)

    for i in range(n - 1):
        min_idx = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]


# Bubble Sort
"""
Bubble Sort
핵심 아이디어: 인접한 두 원소를 비교하고 큰 값을 뒤로 이동시킨다.
시간복잡도: O(n^2)
"""

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


# Insertion Sort
"""
Insertion Sort
핵심 아이디어: 정렬된 부분에서 key가 들어갈 위치를 찾아 삽입한다.
시간복잡도: 최선 O(n), 평균 및 최악 O(n^2)
"""

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr



"""
Quick Sort
핵심 아이디어: pivot을 기준으로 나누고 재귀적으로 정렬한다.
시간복잡도: 평균 O(n log n), 최악 O(n^2)
"""

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


# 실행 시간 비교
N = 10000
data = [random.randint(1, 100000) for _ in range(N)]

# 동일한 데이터로 비교
data1 = data.copy()
data2 = data.copy()
data3 = data.copy()
data4 = data.copy()

start = time.perf_counter()
selection_sort(data1)
end = time.perf_counter()
print("Selection Sort :", end - start, "sec")

start = time.perf_counter()
bubble_sort(data2)
end = time.perf_counter()
print("Bubble Sort    :", end - start, "sec")

start = time.perf_counter()
insertion_sort(data3)
end = time.perf_counter()
print("Insertion Sort :", end - start, "sec")

start = time.perf_counter()
data4 = quick_sort(data4)
end = time.perf_counter()
print("Quick Sort     :", end - start, "sec")
