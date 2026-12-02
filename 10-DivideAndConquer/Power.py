def Power(base, exp):
    
    if exp == 1:
        return base
    if exp == 0:
        return 1
    
    base2 = Power(base, exp // 2)
    if exp % 2 == 0:
        return base2 * base2
    else:
        return base2 * base2 * base
    
# Test
print("2exp5 = ", Power(2, 5))
