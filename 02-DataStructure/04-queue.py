"""
Queue
핵심 아이디어: 먼저 들어온 데이터가 먼저 나간다. (FIFO)
시간복잡도: deque 삽입, 삭제 O(1), list의 삽입 상각 O(1), 맨 앞 삭제 O(n)
"""

from collections import deque

# Queue 생성
queue = deque()

# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)
print(queue)

# Peek
print(queue[0])

# Dequeue
data = queue.popleft()
print(data)
print(queue)

# list를 이용하는 경우
queue = [10, 20, 30]
queue.append(40)
print(queue.pop(0))
print(queue)
