f = open("file.txt")
print(f.close())
f.close()

# the same you can close with statement.

with open("file.txt") as f:
    print(f.read())