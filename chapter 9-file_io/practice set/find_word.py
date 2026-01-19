f = open("poem.txt")
cont = f.read()
if("twinkle" in cont):
    print("yes this is in cont")
else:
    print("sorry this is'nt cont")

f.close()