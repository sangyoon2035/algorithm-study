import numpy as np

"""
Fibonacci (Recursive)
핵심 아이디어: 앞의 두 피보나치 수를 재귀적으로 구하여 더한다.
시간복잡도: O(2^n)
"""
def Fibonacci_recursive(n):
    if n == 0: return 0
    if n == 1 or n == 2: return 1

    return Fibonacci_recursive(n-1) + Fibonacci_recursive(n-2)


"""
Fibonacci (Matrix)
핵심 아이디어: 행렬의 거듭제곱을 이용하여 피보나치 수를 구한다.
시간복잡도: O(log n)
"""
def matrix_Multiply(A, B):
    res = np.matmul(np.array(A), np.array(B))
    return res.tolist()


def matrix_Power(A, n):
    if n > 1:
        A = matrix_Power(A, n//2)
        A = matrix_Multiply(A, A)
        if n % 2:
            B = [[1, 1], [1, 0]]
            A = matrix_Multiply(A, B)
    return A


def Fibonacci(n):
    if n == 0: return 0
    if n == 1 or n == 2: return 1
    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X, n-1)
    return Y[0][0]


# Test
for n in range(15):
    print(n, Fibonacci_recursive(n), Fibonacci(n))
