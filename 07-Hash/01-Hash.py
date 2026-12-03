"""
Hash Function
핵심 아이디어: key의 값을 이용하여 hash table의 주소를 계산한다.
시간복잡도: Division, Multiplication O(1), Digits Folding O(n) (문자열 길이 n)
"""


def division(x, m):
    return x % m


def multiplication(x, m, A):
    return int(m * ((x * A) % 1))


def digitsFolding(Key, TableSize):
    HashValue = 0
    for i in range(len(Key)):
        HashValue += ord(Key[i])
    return HashValue % TableSize


def digitsFolding2(Key, TableSize):
    HashValue = 0
    for i in range(len(Key)):
        HashValue = (HashValue << 3) + ord(Key[i])
    return HashValue % TableSize


# Test
x = 1025390
print('Division:', division(x, 1601))
print('Multiplication:', multiplication(x, 65536, 0.61880339887))
print('Digits Folding:', digitsFolding('Hello', 12289))
print('Digits Folding2:', digitsFolding2('Hello', 12289))
