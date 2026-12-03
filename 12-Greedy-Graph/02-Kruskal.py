"""
Disjoint Set
핵심 아이디어: 각 원소의 부모를 따라 집합의 대표를 찾고 서로 다른 집합을 합친다.
시간복잡도: find, union 최악 O(V)
"""
class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)]

    def find(self, x):
        while x != self.parent[x]:
            x = self.parent[x]
        return x

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            self.parent[rootY] = rootX


"""
Path Compression
핵심 아이디어: 탐색한 노드의 부모를 집합의 root로 바꾼다.
시간복잡도: find, union 최악 O(V), 상각 O(log V)
"""
class DisjointSetCompressed(DisjointSet):
    def find(self, x):
        root = x
        while root != self.parent[root]:
            root = self.parent[root]
        while x != root:
            p = self.parent[x]
            self.parent[x] = root
            x = p
        return root


"""
Kruskal
핵심 아이디어: 가중치가 작은 간선부터 cycle이 생기지 않도록 MST에 추가한다.
시간복잡도: Path Compression 사용 시 O(E log E) (연결 그래프)
"""
def Kruskal(V, E):
    MST = []
    ds = DisjointSetCompressed(len(V))
    index = {v: i for i, v in enumerate(V)}
    SortedE = sorted(E, key=lambda e: e[2])

    for u, v, w in SortedE:
        x = index[u]
        y = index[v]
        if ds.find(x) != ds.find(y):
            MST.append((u, v, w))
            ds.union(x, y)
    return MST


if __name__ == '__main__':
    ds = DisjointSet(10)
    ds.union(1, 2)
    print('Find:', ds.find(2))

    V = list('ABCDEFGHI')
    E = [('A', 'B', 35), ('E', 'F', 82), ('E', 'H', 98),
         ('G', 'I', 106), ('C', 'D', 117), ('F', 'H', 120),
         ('B', 'C', 126), ('B', 'F', 150), ('F', 'G', 154),
         ('C', 'F', 162), ('C', 'G', 220), ('A', 'E', 247)]
    MST = Kruskal(V, E)
    print('MST:', MST)
    print('Total weight:', sum(w for u, v, w in MST))
