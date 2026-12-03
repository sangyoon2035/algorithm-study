"""
Binary Search Tree
핵심 아이디어: 현재 노드보다 작은 값은 왼쪽, 큰 값은 오른쪽에 저장한다.
시간복잡도: 검색, 삽입, 삭제 O(h), 균형 트리 O(log n), 최악 O(n)
"""

class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None


    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None or node.key == key:
            return node
        if key < node.key:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)

    # INSERT
    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)


    def _insert_recursive(self, node, key):

        if node is None:
            return TreeNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)

        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node


    # DELETE
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)


    def _delete_recursive(self, node, key):

        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        else:

            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            successor = self._find_min(node.right)

            node.key = successor.key

            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node


    # Minimum node
    def _find_min(self, node):

        while node.left is not None:
            node = node.left

        return node


    # Inorder Traversal
    def inorder(self):
        self._inorder_recursive(self.root)
        print()


    def _inorder_recursive(self, node):

        if node is not None:
            self._inorder_recursive(node.left)
            print(node.key, end=" ")
            self._inorder_recursive(node.right)

if __name__ == "__main__":
    tree = BST()

    for key in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(key)

    tree.inorder()
    # 20 30 40 50 60 70 80
    print(tree.search(40).key)
    print(tree.search(90))


    tree.delete(20)    
    tree.inorder()
    # 30 40 50 60 70 80


    tree.delete(30)     
    tree.inorder()
    # 40 50 60 70 80


    tree.delete(50)     
    tree.inorder()
    # 40 60 70 80
