"""
Huffman Coding
핵심 아이디어: 빈도가 가장 낮은 두 노드를 반복해서 병합한다.
시간복잡도: Tree 생성 O(n + k log k), 코드표 생성 O(kh)
압축 및 압축 해제 O(L)
n: 문자열 길이, k: 문자 종류의 수, h: Tree 높이(최소 1), L: 비트 수
"""
import heapq


class Node:
    def __init__(self, char=None, left=None, right=None):
        self.char = char
        self.left = left
        self.right = right


def huffmanTree(text):
    freq = {}
    for c in text:
        if c in freq:
            freq[c] += 1
        else:
            freq[c] = 1

    heap = []
    for c in freq:
        heapq.heappush(heap, (freq[c], c, Node(c)))

    if not heap:
        return None

    while len(heap) > 1:
        f1, c1, left = heapq.heappop(heap)
        f2, c2, right = heapq.heappop(heap)

        # 문자 순서에 맞춰 왼쪽과 오른쪽을 정한다.
        if c1 > c2:
            left, right = right, left

        node = Node(None, left, right)
        heapq.heappush(heap, (f1+f2, min(c1, c2), node))

    return heap[0][2]


def makeCode(node, code, codes):
    if node is None:
        return
    if node.char is not None:
        codes[node.char] = code or '0'
    else:
        makeCode(node.left, code+'0', codes)
        makeCode(node.right, code+'1', codes)


def encode(text, codes):
    return ''.join(codes[c] for c in text)


def decode(data, root):
    if root is None:
        return ''
    if root.char is not None:
        return root.char * len(data)

    text = []
    node = root
    for bit in data:
        if bit == '0':
            node = node.left
        else:
            node = node.right
        if node.char is not None:
            text.append(node.char)
            node = root
    return ''.join(text)


if __name__ == '__main__':
    text = 'aaabaacdd'
    root = huffmanTree(text)
    codes = {}
    makeCode(root, '', codes)
    data = encode(text, codes)
    print('Code:', codes)
    print('Original:', text)
    print('Encoded:', data)
    print('ASCII bits:', len(text)*8)
    print('Huffman bits:', len(data))
    print('Decoded:', decode(data, root))
