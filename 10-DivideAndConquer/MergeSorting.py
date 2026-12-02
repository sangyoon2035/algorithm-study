def merge_sort(arr):
    
    if len(arr)<= 1:
        return arr
    
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    
    left = merge_sort(left)
    right = merge_sort(right)
    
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

print("Before sorting:", arr)
print("After sorting:", merge_sort(arr))
