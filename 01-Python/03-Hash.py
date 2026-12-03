"""
Hash (Dictionary)
핵심 아이디어: key와 value를 대응시켜 저장한다.
시간복잡도: 검색, 삽입 평균 O(1), 순회 O(n)
"""
vocab = dict()
vocab['apple'] = '사과'
vocab['ball'] = '공'
vocab['cat'] = '고양이'

print(vocab['ball'])
if 'apple' in vocab:
    print(vocab['apple'])

for key, val in vocab.items():
    print(key, val)
