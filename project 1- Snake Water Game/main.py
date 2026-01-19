import random
'''
1 snake
-1 water
0 gun
'''

comp = random.choice([-1, 0, 1])
ystr = input("Enter choice: ")
yDict = {"s":1, "w":-1, "g":0}
reverseDict = {1:"snake", -1:"water", 0:"gun"}
you = yDict[ystr]

print(f"you choose {reverseDict[you]}\ncomputer choose {reverseDict[comp]}")

if(comp == you):
    print("match draw")

elif(comp == 1 and you == -1):
    print("you win")
elif(comp == 1 and you == 0):
    print("you loose")
elif(comp == -1 and you == 1):
    print("you win")
elif(comp == -1 and you == 0):
    print("you loose")
elif(comp == 0 and you == -1):
    print("you loose")
elif(comp == 0 and you == 1):
    print("you win")

else:
    print("something wrong")