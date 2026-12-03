"""
Red Black Tree
핵심 아이디어: 노드의 색 변경과 회전으로 트리의 균형을 유지한다.
시간복잡도: 검색, 삽입, 삭제 O(log n), 회전 O(1)
"""

class Node:
    def __init__(self, value, color):
        self.value = value
        self.color = color
        self.parent = None
        self.left = None
        self.right = None


class RBTree:
    def __init__(self):
        self.nil = Node('NIL', 'B')
        self.nil.left = self.nil
        self.nil.right = self.nil
        self.root = None

    def get_sibling(self, node):
        if node == node.parent.left:
            return node.parent.right
        return node.parent.left

    def rotate_right(self, tree):
        leftchild = tree.left
        tree.left = leftchild.right
        if leftchild.right and leftchild.right.value != 'NIL':
            leftchild.right.parent = tree
        leftchild.parent = tree.parent

        if tree.parent == None:
            self.root = leftchild
        elif tree == tree.parent.right:
            tree.parent.right = leftchild
        else:
            tree.parent.left = leftchild

        leftchild.right = tree
        tree.parent = leftchild

    def rotate_left(self, tree):
        rightchild = tree.right
        tree.right = rightchild.left
        if rightchild.left and rightchild.left.value != 'NIL':
            rightchild.left.parent = tree
        rightchild.parent = tree.parent

        if tree.parent == None:
            self.root = rightchild
        elif tree == tree.parent.left:
            tree.parent.left = rightchild
        else:
            tree.parent.right = rightchild

        rightchild.left = tree
        tree.parent = rightchild

    def search(self, value):
        node = self.root
        while node and node != self.nil:
            if value == node.value:
                return node
            elif value < node.value:
                node = node.left
            else:
                node = node.right
        return None

    def insert(self, value):
        if self.search(value):
            return
        new_node = Node(value, 'R')
        new_node.left = self.nil
        new_node.right = self.nil
        self.root = self._insert(new_node, self.root)
        self.fix_tree(new_node)

    def _insert(self, node, tree):
        if tree == None and self.root == None:
            return node

        if tree.value < node.value:
            if tree.right == None or tree.right.value == 'NIL':
                tree.right = node
                node.parent = tree
            else:
                self._insert(node, tree.right)
        else:
            if tree.left == None or tree.left.value == 'NIL':
                tree.left = node
                node.parent = tree
            else:
                self._insert(node, tree.left)
        return tree

    def fix_tree(self, node):
        while node.parent and node.parent.color == 'R':
            uncle = self.get_sibling(node.parent)
            # case 1
            if uncle.color == 'R':
                node.parent.color = 'B'
                uncle.color = 'B'
                node.parent.parent.color = 'R'
                node = node.parent.parent
            else:
                if node.parent == node.parent.parent.left:
                    # case 2-1
                    if node == node.parent.right:
                        node = node.parent
                        self.rotate_left(node)
                    # case 2-2
                    node.parent.color = 'B'
                    node.parent.parent.color = 'R'
                    self.rotate_right(node.parent.parent)
                else:
                    # case 2-3
                    if node == node.parent.left:
                        node = node.parent
                        self.rotate_right(node)
                    # case 2-4
                    node.parent.color = 'B'
                    node.parent.parent.color = 'R'
                    self.rotate_left(node.parent.parent)
        self.root.color = 'B'

    def delete(self, value):
        m = self.search(value)
        if m == None:
            return

        if m.left != self.nil and m.right != self.nil:
            node = m.right
            while node.left != self.nil:
                node = node.left
            m.value = node.value
            m = node

        if m.left != self.nil:
            x = m.left
        else:
            x = m.right

        x.parent = m.parent
        if m.parent == None:
            self.root = x
        elif m == m.parent.left:
            m.parent.left = x
        else:
            m.parent.right = x

        if m.color == 'B':
            self.fix_delete(x)
        if self.root == self.nil:
            self.root = None

    def fix_delete(self, x):
        while x != self.root and x.color == 'B':
            parent = x.parent
            sibling = self.get_sibling(x)

            if x == parent.left:
                # Case A
                if sibling.color == 'R':
                    sibling.color = 'B'
                    parent.color = 'R'
                    self.rotate_left(parent)
                    sibling = self.get_sibling(x)

                # Case B
                if sibling.left.color == 'B' and sibling.right.color == 'B':
                    sibling.color = 'R'
                    x = parent
                else:
                    # Case C
                    if sibling.right.color == 'B':
                        sibling.left.color = 'B'
                        sibling.color = 'R'
                        self.rotate_right(sibling)
                        sibling = self.get_sibling(x)
                    # Case D
                    sibling.color = parent.color
                    parent.color = 'B'
                    sibling.right.color = 'B'
                    self.rotate_left(parent)
                    x = self.root
            else:
                # Case A
                if sibling.color == 'R':
                    sibling.color = 'B'
                    parent.color = 'R'
                    self.rotate_right(parent)
                    sibling = self.get_sibling(x)

                # Case B
                if sibling.left.color == 'B' and sibling.right.color == 'B':
                    sibling.color = 'R'
                    x = parent
                else:
                    # Case C
                    if sibling.left.color == 'B':
                        sibling.right.color = 'B'
                        sibling.color = 'R'
                        self.rotate_left(sibling)
                        sibling = self.get_sibling(x)
                    # Case D
                    sibling.color = parent.color
                    parent.color = 'B'
                    sibling.left.color = 'B'
                    self.rotate_right(parent)
                    x = self.root
        x.color = 'B'

    def inorder(self, node):
        if node and node != self.nil:
            self.inorder(node.left)
            print(node.value, node.color)
            self.inorder(node.right)


if __name__ == '__main__':
    tree = RBTree()
    for value in [99, 88, 62, 67, 43, 55, 4, 7]:
        tree.insert(value)

    print('Root:', tree.root.value, tree.root.color)
    tree.inorder(tree.root)

    tree.delete(99)
    tree.delete(43)
    print('After delete:')
    tree.inorder(tree.root)
