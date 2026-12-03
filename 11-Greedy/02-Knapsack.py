"""
Fractional Knapsack
핵심 아이디어: 단위 무게당 이익이 큰 물건부터 넣는다.
시간복잡도: O(n log n)
"""
def fractionalKnapsack(items, W):
    items = sorted(items, key=lambda x: x[1]/x[0], reverse=True)
    benefit = 0
    for wi, bi in items:
        if wi <= W:
            benefit += bi
            W -= wi
        else:
            benefit += bi * W / wi
            break
    return benefit


"""
0/1 Knapsack (Greedy)
핵심 아이디어: 단위 무게당 이익이 큰 물건부터 통째로 넣는다.
시간복잡도: O(n log n)
"""
def greedyKnapsack(items, W):
    items = sorted(items, key=lambda x: x[1]/x[0], reverse=True)
    benefit = 0
    for wi, bi in items:
        if wi <= W:
            benefit += bi
            W -= wi
    return benefit


"""
0/1 Knapsack (Brute Force)
핵심 아이디어: 각 물건을 넣는 경우와 넣지 않는 경우를 비교한다.
시간복잡도: O(2^n)
"""
def bruteForce(items, W, i=0):
    if i == len(items):
        return 0
    wi, bi = items[i]
    if wi > W:
        return bruteForce(items, W, i+1)
    return max(bruteForce(items, W, i+1),
               bi + bruteForce(items, W-wi, i+1))


"""
0/1 Knapsack (DP)
핵심 아이디어: 물건을 넣는 경우와 넣지 않는 경우의 최대 이익을 B에 저장한다.
시간복잡도: O(nW)
"""
def knapsack(items, W):
    n = len(items)
    B = [[0]*(W+1) for i in range(n+1)]

    for i in range(1, n+1):
        wi, bi = items[i-1]
        for w in range(W+1):
            if wi <= w:
                if bi + B[i-1][w-wi] > B[i-1][w]:
                    B[i][w] = bi + B[i-1][w-wi]
                else:
                    B[i][w] = B[i-1][w]
            else:
                B[i][w] = B[i-1][w]

    selected = []
    k = W
    for i in range(n, 0, -1):
        if B[i][k] != B[i-1][k]:
            selected.append(i)
            k -= items[i-1][0]
    selected.reverse()

    return B, selected


if __name__ == '__main__':
    items = [(3, 15), (5, 20), (3, 9), (4, 14)]
    W = 10
    print('Fractional:', fractionalKnapsack(items, W))
    print('0/1 Greedy:', greedyKnapsack(items, W))
    print('0/1 Brute Force:', bruteForce(items, W))
    B, selected = knapsack(items, W)
    print('0/1 DP:', B[len(items)][W])
    print('Items:', selected)

    items = [(2, 3), (3, 4), (4, 5), (5, 6)]
    W = 5
    B, selected = knapsack(items, W)
    print('B Table:')
    for row in B:
        print(row)
    print('Items:', selected)
    print('Benefit:', B[len(items)][W])
    print('Weight:', sum(items[i-1][0] for i in selected))
