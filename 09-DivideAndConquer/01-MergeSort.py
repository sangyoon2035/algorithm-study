"""
Merge Sort
핵심 아이디어: 리스트를 반으로 나누어 정렬한 후 병합한다.
시간복잡도: O(n log n), 최악의 경우 O(n^2)
"""
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    # 분할(Divide)
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # 정복(Conquer)
    left = merge_sort(left)
    right = merge_sort(right)

    # 결합(Combine)
    return merge(left, right)


def merge(left, right):
    merged = list()
    while left and right:
        if left[0] < right[0]:
            merged.append(left.pop(0))
        else:
            merged.append(right.pop(0))

    if left:
        merged += left
    if right:
        merged += right
    return merged


# Test
arr = [5, 1, 6, 4, 8, 3, 7, 9, 2]
print('Before:', arr)
print('After:', merge_sort(arr))
