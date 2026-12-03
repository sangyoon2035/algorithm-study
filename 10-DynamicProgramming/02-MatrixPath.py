"""
Matrix Path (Recursive)
핵심 아이디어: 위쪽과 왼쪽 경로 중 비용이 작은 경로를 선택한다.
시간복잡도: O(2^(i+j))
"""
def matrixPath_recursive(M, i, j):
    if i == 1 and j == 1:
        return M[i-1][j-1]
    elif i == 1:
        return matrixPath_recursive(M, 1, j-1) + M[i-1][j-1]
    elif j == 1:
        return matrixPath_recursive(M, i-1, 1) + M[i-1][j-1]
    else:
        return min(matrixPath_recursive(M, i-1, j),
                   matrixPath_recursive(M, i, j-1)) + M[i-1][j-1]


"""
Matrix Path (DP)
핵심 아이디어: 각 위치까지의 최소 비용을 c에 저장하여 이용한다.
시간복잡도: O(n^2)
"""
def matrixPath(M):
    n = len(M)
    c = [[0]*(n+1) for i in range(n+1)]
    c[1][1] = M[0][0]

    for i in range(2, n+1):
        c[i][1] = M[i-1][0] + c[i-1][1]
    for j in range(2, n+1):
        c[1][j] = M[0][j-1] + c[1][j-1]
    for i in range(2, n+1):
        for j in range(2, n+1):
            c[i][j] = M[i-1][j-1] + min(c[i-1][j], c[i][j-1])
    return c[n][n]


if __name__ == '__main__':
    M = [[6, 7, 12, 5],
         [5, 3, 11, 18],
         [7, 17, 3, 3],
         [8, 10, 14, 9]]
    n = len(M)
    print('Recursive:', matrixPath_recursive(M, n, n))
    print('DP:', matrixPath(M))
