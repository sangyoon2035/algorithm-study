"""
Sort and Sorted (Part 2, pp. 4-5)
핵심 아이디어: sort는 기존 리스트를 정렬하고 sorted는 새 리스트를 반환한다.
시간복잡도: 최악 O(n log n) (key 계산과 비교가 O(1)일 때, 코드 분석)
"""

mylist = [['co', 1, 'Q'], ['bar', 0, 'Z'], ['after', 3, 'X'], ['data', 2, 'Y']]

# sorted
sortlist = sorted(mylist)
print(sortlist)
print(mylist)

# sort
mylist.sort()
print(mylist)

# 내림차순 정렬
print(sorted(mylist, reverse=True))

# 두 번째 원소를 기준으로 정렬
print(sorted(mylist, key=lambda x: x[1]))

# 첫 번째 원소의 길이를 기준으로 정렬
print(sorted(mylist, key=lambda x: len(x[0])))
