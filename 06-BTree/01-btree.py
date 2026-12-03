"""
B-Tree
핵심 아이디어: 한 노드에 여러 key를 저장하고 재분배, 분할, 병합으로 균형을 유지한다.
시간복잡도: 검색, 삽입, 삭제 O(log n) (K가 일정할 때)
"""

class BTreeNode:
    def __init__(self, keys=None, children=None):
        self.keys = keys if keys is not None else []
        self.children = children if children is not None else []
        self.parent = None
        for child in self.children:
            child.parent = self


class BTree:
    def __init__(self, K=5):
        self.K = K
        self.root = BTreeNode()

    def BTreeSearch(self, x):
        t = self.root
        while t is not None:
            i = 0
            while i < len(t.keys) and x > t.keys[i]:
                i += 1
            if i < len(t.keys) and x == t.keys[i]:
                return t
            if not t.children:
                return None
            t = t.children[i]

    def BTreeInsert(self, x):
        r = self.root
        while True:
            i = 0
            while i < len(r.keys) and x > r.keys[i]:
                i += 1
            if i < len(r.keys) and x == r.keys[i]:
                return
            if not r.children:
                break
            r = r.children[i]

        r.keys.insert(i, x)
        if len(r.keys) > self.K:
            self.clearOverflow(r)

    def clearOverflow(self, r):
        p = r.parent
        if p is not None:
            i = p.children.index(r)

            # 왼쪽 형제로 재분배
            if i > 0 and len(p.children[i-1].keys) < self.K:
                left = p.children[i-1]
                left.keys.append(p.keys[i-1])
                p.keys[i-1] = r.keys.pop(0)
                if r.children:
                    child = r.children.pop(0)
                    left.children.append(child)
                    child.parent = left
                return

            # 오른쪽 형제로 재분배
            if i < len(p.children)-1 and len(p.children[i+1].keys) < self.K:
                right = p.children[i+1]
                right.keys.insert(0, p.keys[i])
                p.keys[i] = r.keys.pop()
                if r.children:
                    child = r.children.pop()
                    right.children.insert(0, child)
                    child.parent = right
                return

        # 분할
        m = len(r.keys)//2
        x = r.keys[m]
        right = BTreeNode(r.keys[m+1:], r.children[m+1:])
        r.keys = r.keys[:m]
        r.children = r.children[:m+1]

        if p is None:
            self.root = BTreeNode([x], [r, right])
        else:
            p.keys.insert(i, x)
            p.children.insert(i+1, right)
            right.parent = p
            if len(p.keys) > self.K:
                self.clearOverflow(p)

    def BTreeDelete(self, x):
        v = self.BTreeSearch(x)
        if v is None:
            return

        i = v.keys.index(x)
        r = v
        if v.children:
            r = v.children[i+1]
            while r.children:
                r = r.children[0]
            v.keys[i], r.keys[0] = r.keys[0], v.keys[i]

        r.keys.remove(x)
        if len(r.keys) < self.K//2:
            self.clearUnderflow(r)

    def clearUnderflow(self, r):
        p = r.parent
        if p is None:
            if not r.keys and r.children:
                self.root = r.children[0]
                self.root.parent = None
            return

        i = p.children.index(r)

        # 왼쪽 형제에서 키를 가져옴
        if i > 0 and len(p.children[i-1].keys) > self.K//2:
            left = p.children[i-1]
            r.keys.insert(0, p.keys[i-1])
            p.keys[i-1] = left.keys.pop()
            if left.children:
                child = left.children.pop()
                r.children.insert(0, child)
                child.parent = r
            return

        # 오른쪽 형제에서 키를 가져옴
        if i < len(p.children)-1 and len(p.children[i+1].keys) > self.K//2:
            right = p.children[i+1]
            r.keys.append(p.keys[i])
            p.keys[i] = right.keys.pop(0)
            if right.children:
                child = right.children.pop(0)
                r.children.append(child)
                child.parent = r
            return

        # 형제와 병합
        if i > 0:
            left = p.children[i-1]
            right = r
            i -= 1
        else:
            left = r
            right = p.children[i+1]

        left.keys.append(p.keys.pop(i))
        left.keys += right.keys
        for child in right.children:
            left.children.append(child)
            child.parent = left
        p.children.pop(i+1)

        if len(p.keys) < self.K//2:
            self.clearUnderflow(p)

    def printTree(self, t, depth=0):
        print('    '*depth, t.keys)
        for child in t.children:
            self.printTree(child, depth+1)


# Test
if __name__ == '__main__':
    tree = BTree(5)
    tree.root = BTreeNode([7, 13, 25, 34], [
        BTreeNode([1, 2, 3, 4, 6]), BTreeNode([8, 10]),
        BTreeNode([15, 17, 19, 20]), BTreeNode([27, 28, 30, 33]),
        BTreeNode([37, 38, 40, 41, 45])])

    print('Before insert')
    tree.printTree(tree.root)
    for x in [9, 31, 5, 39, 23, 35, 36, 32]:
        tree.BTreeInsert(x)
    print('After insert')
    tree.printTree(tree.root)

    print('Search 20:', tree.BTreeSearch(20).keys)

    tree = BTree(5)
    tree.root = BTreeNode([15], [
        BTreeNode([4, 8], [BTreeNode([1, 2, 3]), BTreeNode([5, 6, 7]),
                          BTreeNode([9, 10])]),
        BTreeNode([19, 22], [BTreeNode([16, 18]), BTreeNode([20, 21]),
                            BTreeNode([24, 25, 26])])])

    print('Before delete')
    tree.printTree(tree.root)
    for x in [7, 4, 9]:
        tree.BTreeDelete(x)
    print('After delete')
    tree.printTree(tree.root)
