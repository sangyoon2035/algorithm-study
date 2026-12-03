"""
Open Addressing
핵심 아이디어: 충돌이 발생하면 다른 주소를 조사하여 빈자리를 찾는다.
시간복잡도: 삽입, 검색, 삭제 평균 O(1), 최악 O(m) (적정 load factor, m: table 크기)
"""

DELETED = 'DELETED'


def linearProbing(x, i, m):
    return (x % m + i) % m


def quadraticProbing(x, i, m):
    return (x % m + i**2) % m


def doubleHashing(x, i, m):
    # m은 3 이상의 소수
    h = x % m
    f = 1 + x % (m-2)
    return (h + i*f) % m


def hashInsert(T, x, h):
    m = len(T)
    for i in range(m):
        j = h(x, i, m)
        if T[j] is None or T[j] == DELETED:
            T[j] = x
            return j
    return None


def hashSearch(T, x, h):
    m = len(T)
    for i in range(m):
        j = h(x, i, m)
        if T[j] == x:
            return j
        if T[j] is None:
            return None
    return None


def hashDelete(T, x, h):
    j = hashSearch(T, x, h)
    if j is not None:
        T[j] = DELETED


"""
Rehashing
핵심 아이디어: 더 큰 table을 만들고 기존 원소의 hash 주소를 다시 계산한다.
시간복잡도: 평균 O(m) (table 크기를 일정 배수로 늘리는 경우)
"""
def rehash(T, new_m, h):
    new_T = [None] * new_m
    for x in T:
        if x is not None and x != DELETED:
            if hashInsert(new_T, x, h) is None:
                return None
    return new_T


# Test
A = [25, 13, 16, 15, 7, 28, 31, 20, 1, 38]
T = [None] * 13
for x in A:
    hashInsert(T, x, linearProbing)
print('Linear Probing:', T)
hashDelete(T, 1, linearProbing)
print('Delete 1:', T)
print('Search 38:', hashSearch(T, 38, linearProbing))
print('Rehashing:', rehash(T, 29, linearProbing))

T = [None] * 13
for x in [21, 15, 28, 41, 67, 54]:
    hashInsert(T, x, quadraticProbing)
print('Quadratic Probing:', T)

T = [None] * 13
for x in [19, 15, 28, 41, 67]:
    hashInsert(T, x, doubleHashing)
print('Double Hashing:', T)
