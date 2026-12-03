import heapq


"""
Prim
핵심 아이디어: MST에 연결되는 비용 d가 가장 작은 정점을 선택한다.
시간복잡도: Linear Search O(V^2+E)
"""
def Prim(G, r):
    MST = set()
    d = {u: float('inf') for u in G}
    tree = {u: None for u in G}
    d[r] = 0

    while len(MST) != len(G):
        u = min((v for v in G if v not in MST), key=lambda v: d[v])
        if d[u] == float('inf'):
            break
        MST.add(u)
        for v, w in G[u]:
            if v not in MST and w < d[v]:
                d[v] = w
                tree[v] = u
    return d, tree


"""
Prim (Heap)
핵심 아이디어: 최소 Heap을 이용하여 d가 가장 작은 정점을 선택한다.
시간복잡도: O(E log V) (연결 단순 그래프)
"""
def Prim_heap(G, r):
    MST = set()
    d = {u: float('inf') for u in G}
    tree = {u: None for u in G}
    d[r] = 0
    Q = [(0, r)]

    while Q and len(MST) != len(G):
        cost, u = heapq.heappop(Q)
        if u in MST:
            continue
        MST.add(u)
        for v, w in G[u]:
            if v not in MST and w < d[v]:
                d[v] = w
                tree[v] = u
                heapq.heappush(Q, (d[v], v))
    return d, tree


if __name__ == '__main__':
    G = {'A': [('B', 35), ('E', 247)],
         'B': [('A', 35), ('C', 126), ('F', 150)],
         'C': [('B', 126), ('D', 117), ('F', 162), ('G', 220)],
         'D': [('C', 117)],
         'E': [('A', 247), ('F', 82), ('H', 98)],
         'F': [('B', 150), ('C', 162), ('E', 82), ('G', 154), ('H', 120)],
         'G': [('C', 220), ('F', 154), ('I', 106)],
         'H': [('E', 98), ('F', 120)],
         'I': [('G', 106)]}

    d, tree = Prim(G, 'B')
    print('Linear Search:')
    print('d:', d)
    print('tree:', tree)
    print('Total weight:', sum(d.values()))

    d, tree = Prim_heap(G, 'B')
    print('Heap:')
    print('d:', d)
    print('tree:', tree)
    print('Total weight:', sum(d.values()))
