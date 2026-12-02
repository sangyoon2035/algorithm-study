def ThueMorse(idx):
    
    if idx == 0:
        return 0
    if idx == 1:
        return 1
    
    if idx % 2 == 0:
        return ThueMorse(idx//2)
    else:
        return 1-ThueMorse(idx//2)

# Test

print(ThueMorse(5))
