"""
Fibonacci (Recursive)
핵심 아이디어: 앞의 두 항을 재귀적으로 구하여 더한다.
시간복잡도: O(2^n)
"""
import numpy as np


def fib(n):
    if n == 0: return 0
    if n == 1 or n == 2: return 1
    return fib(n-1) + fib(n-2)


"""
Fibonacci (Tabulation)
핵심 아이디어: 작은 항부터 계산하여 FT에 저장한다.
시간복잡도: O(n)
"""
def iter_fib(n):
    if n <= 1:
        return n
    FT = [0] * (n+1)
    FT[1] = 1
    for i in range(2, n+1):
        FT[i] = FT[i-1] + FT[i-2]
    return FT[n]


"""
Fibonacci (Memoization)
핵심 아이디어: 재귀 호출의 결과를 memo에 저장하여 재사용한다.
시간복잡도: O(n)
"""
def fibonacci(n, memo):
    if n <= 1:
        return n
    if memo[n] != -1:
        return memo[n]
    memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)
    return memo[n]


"""
Fibonacci (Matrix)
핵심 아이디어: 행렬의 거듭제곱에서 지수를 반으로 줄여 계산한다.
시간복잡도: O(log n) (행렬 곱셈 횟수 기준)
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


def log_fib(n):
    if n == 0: return 0
    if n == 1 or n == 2: return 1
    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X, n-1)
    return Y[0][0]


if __name__ == '__main__':
    n = 40
    print('FIB iterative version:', iter_fib(n))
    print('FIB recursive version O(log n):', log_fib(n))
    print('FIB recursive version:', fib(n))
    memo = [0, 1] + [-1] * 100
    print('FIB memoization:', fibonacci(n, memo))
