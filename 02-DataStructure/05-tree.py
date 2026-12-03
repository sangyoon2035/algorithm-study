"""
Tree
핵심 아이디어: left child는 2k+1, right child는 2k+2 위치에 저장한다.
시간복잡도: 배열 변환 최악의 경우에 O(n²+m), n은 노드 수, m은 결과 배열 길이
"""

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def tree_to_array(root):
    if root is None:
        return []

    array = []
    queue = [(root, 0)]

    while queue:
        node, index = queue.pop(0)
        if index >= len(array):
            array.extend([None] * (index - len(array) + 1))
        array[index] = node.key
        if node.left:
            queue.append((node.left, 2*index + 1))
        if node.right:
            queue.append((node.right, 2*index + 2))
    return array


if __name__ == '__main__':
    # Nested List
    tree = ['A', ['B', ['C'], ['D', ['E'], ['F']]],
            ['G', ['H']], ['I', ['J', ['K']]]]
    print(tree)

    # Adjacency List
    Tree = {'A': ['B', 'G', 'I'], 'B': ['C', 'D'], 'G': ['H'],
            'I': ['J'], 'C': [], 'D': ['E', 'F'], 'H': [],
            'J': ['K'], 'E': [], 'F': [], 'K': []}
    print(Tree)

    # 완전 이진 트리
    binary_tree_root = Node(2)
    binary_tree_root.left = Node(7)
    binary_tree_root.right = Node(52)
    binary_tree_root.left.left = Node(13)
    binary_tree_root.left.right = Node(8)
    binary_tree_root.right.left = Node(67)
    binary_tree_root.right.right = Node(161)
    binary_tree_root.left.left.left = Node(17)
    binary_tree_root.left.left.right = Node(43)
    binary_tree_root.left.right.left = Node(88)
    binary_tree_root.left.right.right = Node(37)
    array_representation = tree_to_array(binary_tree_root)
    print(array_representation)
