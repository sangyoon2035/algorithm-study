"""
Matrix Chain Multiplication (Recursive)
핵심 아이디어: 가능한 분할 위치 k에 대해 최소 곱셈 비용을 구한다.
시간복잡도: O(3^n)
"""
def rMatrixChain(p, i, j):
    if i == j:
        return 0
    cost = float('inf')
    for k in range(i, j):
        q = rMatrixChain(p, i, k) + rMatrixChain(p, k+1, j) + p[i-1]*p[k]*p[j]
        if q < cost:
            cost = q
    return cost


"""
Matrix Chain Multiplication (DP)
핵심 아이디어: 짧은 행렬 구간부터 최소 곱셈 비용을 m에 저장한다.
시간복잡도: O(n^3)
"""
def matrixChain(p):
    n = len(p)-1
    m = [[0]*(n+1) for i in range(n+1)]

    for r in range(1, n):
        for i in range(1, n-r+1):
            j = i+r
            m[i][j] = float('inf')
            for k in range(i, j):
                q = m[i][k] + m[k+1][j] + p[i-1]*p[k]*p[j]
                if q < m[i][j]:
                    m[i][j] = q
    return m[1][n]


if __name__ == '__main__':
    p = [4, 5, 9, 8, 10, 100, 5]
    print('Recursive:', rMatrixChain(p, 1, len(p)-1))
    print('DP:', matrixChain(p))

    p = [10, 100, 5, 50]
    print('DP:', matrixChain(p))
