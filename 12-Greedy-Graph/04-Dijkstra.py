"""
Dijkstra
핵심 아이디어: 시작 정점으로부터 거리 d가 가장 작은 정점을 선택하고 인접 정점의 거리를 갱신한다.
시간복잡도: Linear Search O(V^2+E)
"""
def Dijkstra(G, r):
    S = set()
    d = {u: float('inf') for u in G}
    prev = {u: None for u in G}
    d[r] = 0

    while len(S) != len(G):
        u = min((v for v in G if v not in S), key=lambda v: d[v])
        if d[u] == float('inf'):
            break
        S.add(u)
        for v, w in G[u]:
            if v not in S and d[u]+w < d[v]:
                d[v] = d[u]+w
                prev[v] = u
    return d, prev


if __name__ == '__main__':
    G = {'A': [('E', 247)],
         'B': [('A', 35), ('C', 126), ('F', 150)],
         'C': [('D', 117), ('F', 162), ('G', 220)],
         'D': [],
         'E': [('H', 98)],
         'F': [('E', 82), ('G', 154), ('H', 120)],
         'G': [('I', 106)],
         'H': [],
         'I': []}

    d, prev = Dijkstra(G, 'B')
    print('Vertex\td\tprev')
    for v in G:
        print(v, d[v], prev[v], sep='\t')
