"""
Heap
핵심 아이디어: Min Heap의 root에 최솟값이 저장된다.
시간복잡도: 생성 O(n), 삽입, 삭제 O(log n), 최솟값 확인 O(1)
"""

import heapq

h = list()
heapq.heappush(h, 10)
heapq.heappush(h, 43)
heapq.heappush(h, 76)
heapq.heappush(h, 5)
print(h)

# 최솟값 확인 및 삭제
print(h[0])
print(heapq.heappop(h))
print(h)

# list를 heap으로 변환
h = [10, 43, 76, 5]
heapq.heapify(h)
print(h)
while h:
    print(heapq.heappop(h))
