"""
Doubly Linked List1
핵심 아이디어: head node를 두고 llink, rlink로 원형 이중 연결 리스트를 구성한다.
시간복잡도: 노드를 알고 있을 때 삽입, 삭제 O(1)
"""

class DListNode:
    def __init__(self, data=None):
        self.data = data
        self.llink = None
        self.rlink = None


class DoublyLinkedList:
    def __init__(self):
        self.head = DListNode()

        self.head.llink = self.head
        self.head.rlink = self.head


    def insert(self, before, data):
        newnode = DListNode(data)

        newnode.llink = before
        newnode.rlink = before.rlink
        before.rlink.llink = newnode
        before.rlink = newnode

        return newnode


    def delete(self, removed):
        if removed == self.head:
            return

        removed.llink.rlink = removed.rlink
        removed.rlink.llink = removed.llink


    def print_list(self):
        p = self.head.rlink

        while p != self.head:
            print(p.data, end=" ")
            p = p.rlink

        print()

if __name__ == '__main__':

    L = DoublyLinkedList()

    n1 = L.insert(L.head, 10)
    n2 = L.insert(n1, 20)
    n3 = L.insert(n2, 30)

    L.print_list()

    L.delete(n2)

    L.print_list()
