"""
Quick Sort
핵심 아이디어: pivot을 기준으로 배열을 분할하고 각 부분을 재귀적으로 정렬한다.
시간복잡도: 평균 O(n log n), 최악 O(n^2)
"""
import random


def quickSort(A, p, r):
    if p < r:
        q = partition(A, p, r)
        quickSort(A, p, q-1)
        quickSort(A, q+1, r)


def partition(A, p, r):
    x = A[r]
    i = p-1
    for j in range(p, r):
        if A[j] < x:
            i += 1
            A[i], A[j] = A[j], A[i]
    A[i+1], A[r] = A[r], A[i+1]
    return i+1


"""
Randomized Quick Sort
핵심 아이디어: pivot을 무작위로 선택한 후 퀵 정렬을 수행한다.
시간복잡도: 평균 O(n log n), 최악 O(n^2)
"""
def randomQuickSort(A, p, r):
    if p < r:
        k = random.randint(p, r)
        A[k], A[r] = A[r], A[k]
        q = partition(A, p, r)
        randomQuickSort(A, p, q-1)
        randomQuickSort(A, q+1, r)


"""
Quick Select
핵심 아이디어: partition을 이용하여 i번째 작은 원소가 있는 부분만 탐색한다.
시간복잡도: 평균 O(n), 최악 O(n^2)
"""
def select(A, p, r, i):
    if p == r:
        return A[p]
    q = partition(A, p, r)
    k = q-p+1
    if i < k:
        return select(A, p, q-1, i)
    elif i == k:
        return A[q]
    else:
        return select(A, q+1, r, i-k)


# Test
A = [31, 8, 48, 73, 11, 3, 20, 29, 65, 15]
B = A[:]
quickSort(B, 0, len(B)-1)
print('Quick Sort:', B)

B = A[:]
randomQuickSort(B, 0, len(B)-1)
print('Randomized Quick Sort:', B)

B = A[:]
print('2nd:', select(B, 0, len(B)-1, 2))
B = A[:]
print('7th:', select(B, 0, len(B)-1, 7))
