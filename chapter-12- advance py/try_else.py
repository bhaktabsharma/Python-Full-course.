try:
    a = int(input("Hey, Enter a valid num: "))

except Exception as e:
    print(e)
else:
    print("I'm inside else")