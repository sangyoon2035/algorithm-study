"""
Coin Change (Greedy)
핵심 아이디어: 단위가 큰 동전부터 선택한다.
시간복잡도: O(k), k는 동전 종류의 수
"""
def greedyChange(n, coins):
    result = []
    for c in coins:
        result.append(n // c)
        n %= c
    return result, n


"""
Coin Change (DP)
핵심 아이디어: 2원과 5원 동전을 사용한 최소 개수를 coin에 저장한다.
시간복잡도: O(n)
"""
def dpChange(n):
    coin = [0, -1, 1, -1, 2, 1] + [-1] * max(0, n-5)
    for i in range(6, n+1):
        if coin[i-2] == -1:
            if coin[i-5] != -1:
                coin[i] = coin[i-5] + 1
        elif coin[i-5] == -1:
            coin[i] = coin[i-2] + 1
        else:
            coin[i] = min(coin[i-2], coin[i-5]) + 1
    return coin[n]


if __name__ == '__main__':
    n = 800
    for coins in [[500, 100, 50, 10], [500, 400, 100, 50, 10]]:
        count, remain = greedyChange(n, coins)
        print('Coins:', coins)
        print('Count:', count)
        print('Total:', sum(count), 'Remain:', remain)

    print('400 + 400:', 2)
    print('DP (6):', dpChange(6))
    print('DP (8):', dpChange(8))
    print('DP (11):', dpChange(11))
