import random
n = random.randint(1, 100)
a = -1
Guessess = 1
while(a != n):
    a = int(input("Guess the number: "))
    if(a > n):
        print("Guess lower number pls :")
        Guessess += 1
    elif(a<n):
        print("Guess higher number pls :")
        Guessess += 1

print(f"You Guess the right number {n} in  {Guessess} attempt")