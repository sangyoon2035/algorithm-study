"""
Heap Sort
핵심 아이디어: 최대 Heap을 구성하고 최댓값을 하나씩 배열의 뒤에 배치한다.
시간복잡도: 힙 구성 O(n), 최댓값 삭제 O(log n), 정렬 O(n log n)
"""
def percolateDown(A, k, n):
    child = 2*k+1
    right = 2*k+2
    if child <= n-1:
        if right <= n-1 and A[child] < A[right]:
            child = right
        if A[k] < A[child]:
            A[k], A[child] = A[child], A[k]
            percolateDown(A, child, n)


def buildHeap(A):
    n = len(A)
    for i in range((n-2)//2, -1, -1):
        percolateDown(A, i, n)


def deleteMax(A, n):
    max = A[0]
    A[0] = A[n-1]
    n -= 1
    percolateDown(A, 0, n)
    return max


def heapSort(A):
    n = len(A)
    buildHeap(A)
    for i in range(n-1, 0, -1):
        A[i] = deleteMax(A, i+1)


# Test
A = [4, 2, 8, 7, 3, 3, 5, 1, 9]
print('Before:', A)
heapSort(A)
print('After:', A)
