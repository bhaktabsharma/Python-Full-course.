def divisible5(n):
    if n % 5 == 0:
        return True
    return False

s = [556, 345, 12345, 6345, 13643, 73536, 1353]
f = list(filter(divisible5, s))
print(f)