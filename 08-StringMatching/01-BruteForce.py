"""
Brute Force Search
핵심 아이디어: 패턴을 한 칸씩 이동하며 문자를 비교한다.
시간복잡도: O(mn)
"""


def BruteForce(Text, TextSize, Start, Pattern, PatternSize):
    for i in range(Start, TextSize - PatternSize + 1):
        j = 0
        while j < PatternSize:
            if Text[i+j] != Pattern[j]:
                break
            j += 1
        if j >= PatternSize:
            return i
    return -1


# Test
Text = 'boboycatsoaropt'
Pattern = 'soar'
print(BruteForce(Text, len(Text), 0, Pattern, len(Pattern)))
