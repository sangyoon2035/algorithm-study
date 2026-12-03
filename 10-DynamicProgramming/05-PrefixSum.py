"""
Prefix Sum
핵심 아이디어: 각 위치까지의 누적 합을 저장하고 이를 이용하여 구간 합을 구한다.
시간복잡도: 누적 합 O(n^2), 구간 합 O(1)
"""
def prefixSum(data):
    n = len(data)
    dp = [[0]*(n+1) for i in range(n+1)]

    for i in range(1, n+1):
        for j in range(1, n+1):
            dp[i][j] = dp[i][j-1] + dp[i-1][j] - dp[i-1][j-1] + data[i-1][j-1]
    return dp


def rangeSum(dp, x1, y1, x2, y2):
    result = dp[x2][y2] - dp[x2][y1-1] - dp[x1-1][y2] + dp[x1-1][y1-1]
    return result


if __name__ == '__main__':
    data = [[1, 4, 5, 10, 3],
            [2, 8, 9, 9, 5],
            [1, 3, 4, 9, 0],
            [2, 7, 6, 2, 0],
            [3, 4, 5, 8, 11]]

    dp = prefixSum(data)
    print('Range sum:', rangeSum(dp, 3, 2, 4, 4))
    print('Total sum:', rangeSum(dp, 1, 1, 5, 5))
