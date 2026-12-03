"""
LCS (Recursive)
핵심 아이디어: 두 문자열의 마지막 문자를 비교하며 부분 문제를 푼다.
시간복잡도: O(2^(m+n))
"""
def LCS_recursive(X, Y, m, n):
    if m == 0 or n == 0:
        return 0
    elif X[m-1] == Y[n-1]:
        return LCS_recursive(X, Y, m-1, n-1) + 1
    else:
        return max(LCS_recursive(X, Y, m-1, n),
                   LCS_recursive(X, Y, m, n-1))


"""
LCS (DP)
핵심 아이디어: LCS 길이를 dp에 저장하고 역으로 이동하며 공통 문자를 찾는다.
시간복잡도: O(mn)
"""
def LCS(X, Y):
    m = len(X)
    n = len(Y)
    dp = [[None]*(n+1) for i in range(m+1)]

    for i in range(m+1):
        for j in range(n+1):
            if i == 0 or j == 0:
                dp[i][j] = 0
            elif X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    index = dp[m][n]
    lcs = [''] * (index+1)
    lcs[index] = ''
    i = m
    j = n

    while i > 0 and j > 0:
        if X[i-1] == Y[j-1]:
            lcs[index-1] = X[i-1]
            i -= 1
            j -= 1
            index -= 1
        elif dp[i-1][j] > dp[i][j-1]:
            i -= 1
        else:
            j -= 1
    return dp[m][n], ''.join(lcs)


if __name__ == '__main__':
    X = 'GOOD MORNING.'
    Y = 'GUTEN MORGEN.'
    print('Recursive:', LCS_recursive(X, Y, len(X), len(Y)))
    length, lcs = LCS(X, Y)
    print('LCS length:', length)
    print('LCS:', lcs)
