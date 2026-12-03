from collections import deque


"""
Graph Representation
핵심 아이디어: 정점 사이의 연결 관계를 행렬 또는 인접 리스트로 표현한다.
시간복잡도: 행렬 생성 O(V^2+E), 인접 리스트 생성 O(V+E)
"""
def adjacencyMatrix(V, E, directed=False):
    A = [[0]*V for i in range(V)]
    for u, v in E:
        A[v-1][u-1] = 1
        if not directed:
            A[u-1][v-1] = 1
    return A


def adjacencyList(V, E, directed=False):
    L = [[] for i in range(V+1)]
    for u, v in E:
        L[u].append(v)
        if not directed:
            L[v].append(u)
    return L


"""
DFS
핵심 아이디어: 방문하지 않은 인접 정점을 재귀적으로 탐색한다.
시간복잡도: O(V+E)
"""
def DFS(V, L, visited):
    print(V, end=' ')
    visited[V] = True
    for v in L[V]:
        if not visited[v]:
            DFS(v, L, visited)


"""
BFS
핵심 아이디어: Queue에 인접 정점을 넣고 순서대로 방문한다.
시간복잡도: O(V+E)
"""
def BFS(V, L, visited):
    queue = deque()
    visited[V] = True
    queue.append(V)

    while queue:
        u = queue.popleft()
        print(u, end=' ')
        for v in L[u]:
            if not visited[v]:
                visited[v] = True
                queue.append(v)


if __name__ == '__main__':
    E = [(1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (2, 5), (4, 5)]
    print('Adjacency Matrix:')
    for row in adjacencyMatrix(5, E):
        print(row)
    print('Adjacency List:', adjacencyList(5, E)[1:])

    E = [(1, 2), (1, 3), (2, 3), (1, 4), (1, 5), (2, 5), (5, 4)]
    print('Directed Adjacency Matrix (row: to, column: from):')
    for row in adjacencyMatrix(5, E, True):
        print(row)

    E = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 4),
         (3, 6), (4, 5), (4, 7), (5, 7), (6, 7)]
    L = adjacencyList(7, E, True)
    print('DFS:', end=' ')
    DFS(1, L, [False]*8)
    print()
    print('BFS:', end=' ')
    BFS(1, L, [False]*8)
    print()
