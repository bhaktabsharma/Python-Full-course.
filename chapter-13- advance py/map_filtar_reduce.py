from functools import reduce
# map function
l = [5, 4, 2, 11, 2, 4]

square = lambda x:x*x

squareList = map(square, l)
print(list(squareList))

# filtar func
def even(n):
    if n % 2 == 0:
        return True
    return False

onlyeven = filter(even, l)
print(list(onlyeven))
 
# reduce example
def sum(a, b):
    return a + b
mul = lambda x, y : x*y

print(reduce(sum, l))
print(reduce(mul, l))