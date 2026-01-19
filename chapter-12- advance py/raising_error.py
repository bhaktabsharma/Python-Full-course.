a = int(input("enter your num: "))
b = int(input("enter your num: "))

if(b == 0):
    raise ZeroDivisionError("Hey our program is not conduct by that way to divide zero")

print(f"division of a/b is {a/b}")