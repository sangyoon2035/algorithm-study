"""
Merge Sort
핵심 아이디어: 배열을 반으로 나누어 각각 정렬한 후 병합한다.
시간복잡도: O(n log n)
"""
def mergeSort(A, p, r):
    if p < r:
        q = (p+r)//2
        mergeSort(A, p, q)
        mergeSort(A, q+1, r)
        merge(A, p, q, r)


def merge(A, p, q, r):
    i = p
    j = q+1
    t = 0
    tmp = [0]*(r-p+1)

    while i <= q and j <= r:
        if A[i] <= A[j]:
            tmp[t] = A[i]
            i += 1
        else:
            tmp[t] = A[j]
            j += 1
        t += 1

    while i <= q:
        tmp[t] = A[i]
        t += 1
        i += 1

    while j <= r:
        tmp[t] = A[j]
        t += 1
        j += 1

    i = p
    t = 0
    while i <= r:
        A[i] = tmp[t]
        i += 1
        t += 1


# Test
A = [31, 3, 65, 73, 8, 11, 20, 29, 48, 15]
print('Before:', A)
mergeSort(A, 0, len(A)-1)
print('After:', A)
