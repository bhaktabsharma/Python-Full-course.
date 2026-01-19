try:
    a = int(input("Entre a: "))
    b = int(input("Entre b: "))
    print(a/b)

except ZeroDivisionError as v:
    print("Infinte")
