"""
Thue-Morse (List)
핵심 아이디어: 0과 1을 뒤집은 리스트를 뒤에 붙인다.
시간복잡도: O(n), 공간복잡도: O(n)
"""
def ThueMorse_list(idx):
    morse = [0, 1]
    j = 2
    while j <= idx:
        morse += [1-x for x in morse]
        j *= 2
    return morse[idx]


"""
Thue-Morse (Recursive)
핵심 아이디어: 인덱스를 반으로 줄이고 홀수일 때 값을 뒤집는다.
시간복잡도: O(log n)
"""
def ThueMorse(idx):
    if idx == 0: return 0
    if idx == 1: return 1

    if idx % 2 == 0:
        return ThueMorse(idx//2)
    else:
        return 1-ThueMorse(idx//2)


# Test
print('List:', [ThueMorse_list(idx) for idx in range(16)])
print('Recursive:', [ThueMorse(idx) for idx in range(16)])
