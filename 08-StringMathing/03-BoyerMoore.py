"""
Boyer-Moore
핵심 아이디어: 오른쪽부터 비교하고 Bad Character와 Good Suffix 중 큰 이동거리를 사용한다.
시간복잡도: 테이블 생성 O(m) (ASCII 기준), 검색 최악 O(mn)
"""


def BuildBCT(pattern, BCT):
    for i in range(len(BCT)):
        BCT[i] = -1
    for i in range(len(pattern)):
        BCT[ord(pattern[i])] = i


def BuildGST(pattern, suffix, GST):
    m = len(pattern)

    suffix[m-1] = m
    g = m-1
    f = m-1

    for i in range(m-2, -1, -1):
        if i > g and suffix[i+m-1-f] < i-g:
            suffix[i] = suffix[i+m-1-f]
        else:
            if i < g:
                g = i
            f = i
            while g >= 0 and pattern[g] == pattern[g+m-1-f]:
                g -= 1
            suffix[i] = f-g

    for i in range(0, m, 1):
        GST[i] = m

    j = 0
    for i in range(m-1, -1, -1):
        if suffix[i] == i+1:
            while j < m-1-i:
                if GST[j] == m:
                    GST[j] = m-1-i
                j += 1
    for i in range(0, m-1, 1):
        GST[m-1-suffix[i]] = m-1-i


def boyer_moore_search(pattern, BCT, GST, text):
    n = len(text)
    m = len(pattern)
    i = 0

    while i <= n-m:
        j = m-1
        while j >= 0 and pattern[j] == text[i+j]:
            j -= 1
        if j < 0:
            return i
        i += max(GST[j], j-BCT[ord(text[i+j])])
    return -1


# Test
pattern = 'GCAGAGAG'
suffix = [0] * len(pattern)
GST = [0] * len(pattern)
BCT = [-1] * 128
BuildBCT(pattern, BCT)
BuildGST(pattern, suffix, GST)
print('Suffix:', suffix)
print('GST:', GST)
print('BCT (A, C, G):', BCT[ord('A')], BCT[ord('C')], BCT[ord('G')])

text = 'BABCDEACDEAA'
pattern = 'ABCDE'
suffix = [0] * len(pattern)
GST = [0] * len(pattern)
BuildBCT(pattern, BCT)
BuildGST(pattern, suffix, GST)
print('Index:', boyer_moore_search(pattern, BCT, GST, text))
