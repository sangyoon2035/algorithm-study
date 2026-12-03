"""
Power (Linear)
핵심 아이디어: base를 exp번 곱한다.
시간복잡도: O(n)
"""
def Power_linear(base, exp):
    result = 1
    for _ in range(exp):
        result *= base
    return result


"""
Power (Recursive)
핵심 아이디어: 지수를 반으로 나누어 계산하고 그 결과를 제곱한다.
시간복잡도: O(log n)
"""
def Power(base, exp):
    if exp == 1:
        return base
    if exp == 0:
        return 1

    base2 = Power(base, exp//2)
    if exp % 2 == 0:
        return base2 * base2
    else:
        return base2 * base2 * base


"""
Power (Iterative)
핵심 아이디어: 지수를 반으로 줄이고 base를 제곱하며 홀수일 때 result에 곱한다.
시간복잡도: O(log n)
"""
def Power_iterative(base, exp):
    result = 1
    while exp > 0:
        if exp % 2 == 1:
            result *= base
        exp //= 2
        if exp > 0:
            base *= base
    return result


# Test
base = 5
for exp in [0, 12, 19]:
    print('exp:', exp)
    print('Linear:', Power_linear(base, exp))
    print('Recursive:', Power(base, exp))
    print('Iterative:', Power_iterative(base, exp))
