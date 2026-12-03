"""
Selection Sort
핵심 아이디어: 정렬되지 않은 부분에서 가장 큰 값을 찾아 맨 뒤로 보낸다.
시간복잡도: O(n^2)
"""
def selectionSort(A, n):
    for last in range(n-1, 0, -1):
        k = 0
        for i in range(1, last+1):
            if A[i] > A[k]:
                k = i
        A[k], A[last] = A[last], A[k]


"""
Bubble Sort
핵심 아이디어: 인접한 두 원소를 비교하여 순서가 맞지 않으면 교환한다.
시간복잡도: O(n^2)
"""
def bubbleSort(A, n):
    for last in range(n-1, 0, -1):
        for i in range(last):
            if A[i] > A[i+1]:
                A[i], A[i+1] = A[i+1], A[i]


"""
Bubble Sort2
핵심 아이디어: 한 번도 교환이 일어나지 않으면 정렬을 종료한다.
시간복잡도: 최선 O(n), 평균 및 최악 O(n^2)
"""
def bubbleSort2(A, n):
    for last in range(n-1, 0, -1):
        sorted = True
        for i in range(last):
            if A[i] > A[i+1]:
                A[i], A[i+1] = A[i+1], A[i]
                sorted = False
        if sorted:
            return


"""
Insertion Sort
핵심 아이디어: 정렬된 부분에서 newitem이 들어갈 위치를 찾아 삽입한다.
시간복잡도: 최선 O(n), 평균 및 최악 O(n^2)
"""
def insertionSort(A, n):
    for i in range(1, n):
        newitem = A[i]
        j = i-1
        while j >= 0 and newitem < A[j]:
            A[j+1] = A[j]
            j -= 1
        A[j+1] = newitem


"""
Recursive Insertion Sort
핵심 아이디어: 앞의 n-1개를 재귀적으로 정렬한 후 마지막 원소를 삽입한다.
시간복잡도: 최선 O(n), 평균 및 최악 O(n^2)
"""
def recursiveInsertionSort(A, n):
    if n > 1:
        recursiveInsertionSort(A, n-1)
        newitem = A[n-1]
        j = n-2
        while j >= 0 and newitem < A[j]:
            A[j+1] = A[j]
            j -= 1
        A[j+1] = newitem


# Test
A = [8, 31, 48, 73, 3, 65, 20, 29, 11, 15]
B = A[:]
selectionSort(B, len(B))
print('Selection Sort:', B)

B = A[:]
bubbleSort(B, len(B))
print('Bubble Sort:', B)

B = A[:]
bubbleSort2(B, len(B))
print('Bubble Sort2:', B)

B = A[:]
insertionSort(B, len(B))
print('Insertion Sort:', B)

B = [5, 2, 4, 3]
recursiveInsertionSort(B, len(B))
print('Recursive Insertion Sort:', B)
