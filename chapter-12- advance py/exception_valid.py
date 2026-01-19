try:
    a = int(input("Hey, Enter a valid num: "))

    print(a)
except ValueError as v:
    print(v)
    print("hello")
except Exception as e:
    print(e)

print("Thank you")