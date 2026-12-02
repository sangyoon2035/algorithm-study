"""
Regular Expression (Part 2, pp. 31-37, 40)
핵심 아이디어: 정규표현식으로 문자열에서 원하는 패턴을 찾는다.
시간복잡도: 아래 패턴 검색 O(n), n은 문자열 길이 (코드 분석)
"""

import re

# match, search, findall
text = 'This is Test #345.'
pattern = r'[0-9]+'

print(re.match(pattern, text))

m = re.search(pattern, text)
if m:
    print(m.group())
    print(m.start(), m.end())
    print(m.span())

res = re.findall(pattern, 'Tel: 555-7890 Test #345.')
print(res)

# 전화번호 검색 (37p)
text = 'Tel: 010-0000-0000'
m = re.search(r'0\d{1,2}-\d{3,4}-\d{4}', text)
if m:
    print(m.group())
