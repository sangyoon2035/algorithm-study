"""
Sort and Lambda
핵심 아이디어: sort와 sorted로 정렬하고 lambda로 정렬 기준을 지정한다.
시간복잡도: 정렬 최악 O(n log n), filter와 map O(n)
"""
mylist = [["co", 1, "Q"], ["bar", 0, "Z"], ["after", 3, "X"], ["data", 2, "Y"]]
sortlist = sorted(mylist)
print(sortlist)
print(mylist)
mylist.sort()
print(mylist)
print(sorted(mylist, reverse=True))
print(sorted(mylist, key=lambda x: x[1]))

mylist = [["co", 1, "Q"], ["bar", 1, "Z"], ["after", 3, "X"], ["data", 2, "Y"]]
print(sorted(mylist, key=lambda x: (x[1], x[0])))

# List comprehension
numbers = [12, 13, 14]
doubled = [x*2 for x in numbers]
print(doubled)

# Lambda
l = ["1", "2", "9", "0", "-1", "-2"]
print(sorted(l, key=lambda x: int(x)))
print(list(filter(lambda x: int(x) > 0 and int(x) % 2 == 0, l)))
print(list(map(lambda x: str(int(x)+10), l)))
