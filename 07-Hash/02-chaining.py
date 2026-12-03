"""
Chaining
핵심 아이디어: 같은 hash 주소를 갖는 원소를 linked list로 연결한다.
시간복잡도: 삽입 O(1), 검색, 삭제 평균 O(1), 최악 O(n) (적정 load factor)
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def hashInsert(T, x):
    j = x % len(T)
    node = Node(x)
    node.next = T[j]
    T[j] = node


def hashSearch(T, x):
    j = x % len(T)
    node = T[j]
    while node is not None:
        if node.data == x:
            return node
        node = node.next
    return None


def hashDelete(T, x):
    j = x % len(T)
    node = T[j]
    prev = None
    while node is not None:
        if node.data == x:
            if prev is None:
                T[j] = node.next
            else:
                prev.next = node.next
            return
        prev = node
        node = node.next


def print_table(T):
    for i in range(len(T)):
        node = T[i]
        values = []
        while node is not None:
            values.append(node.data)
            node = node.next
        print(i, ':', values)


# Test
T = [None] * 13
A = [25, 13, 16, 15, 7, 29]
for x in A:
    hashInsert(T, x)
print_table(T)
print('Search 29:', hashSearch(T, 29) is not None)
hashDelete(T, 16)
print('Delete 16:')
print_table(T)
