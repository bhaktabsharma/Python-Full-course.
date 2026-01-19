def gretest(a, b, c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c
    
a = 3
b = 0
c = 1

print(gretest(a, b, c))