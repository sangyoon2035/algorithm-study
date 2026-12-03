"""
Regular Expression
핵심 아이디어: 정규표현식으로 원하는 문자열을 찾는다.
시간복잡도: 아래 패턴 검색 O(n)
"""
import re

text = 'This is Test #345.'
print(re.match(r'[0-9]+', text))
m = re.search(r'[0-9]+', text)
if m:
    print(m.group())
    print(m.span())
print(re.findall(r'[0-9]+', 'Tel: 555-7890 Test #345.'))

# 전화번호 검색
text = 'Tel: 010-0000-0000'
print(re.findall(r'0\d{1,2}-\d{3,4}-\d{4}', text))

text = '(02) 456-4567 042)787-9898 2020-2022)7775-7456'
pattern = r'(?:^|\D)(0\d{1,2})[-\)]\s?(\d{3,4})-(\d{4})'
for a, b, c in re.findall(pattern, text):
    print(a + '-' + b + '-' + c)
