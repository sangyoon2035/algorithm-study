"""
Hash (Dictionary) (Part 1, pp. 105-109, 112)
핵심 아이디어: key와 value를 대응시키고 key를 이용하여 접근한다.
시간복잡도: key 검색 및 삽입 평균 O(1), 전체 순회 O(n) (코드 분석)
"""

vocab = dict()
vocab['apple'] = '사과'
vocab['ball'] = '공'
vocab['cat'] = '고양이'

print(vocab['ball'])

if 'apple' in vocab:
    print(vocab['apple'])

print(vocab.keys())
print(vocab.values())
print(vocab.items())

for key, val in vocab.items():
    print(key, val)
