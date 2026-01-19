f = open("poem.txt")
lines = f.readlines()

lineno = 1
for line in lines:
    if("star" in line):
        print(f"yes this is in: line no {lineno}")
        break
    lineno +=1


else:
    print("sorry this is'nt cont")
