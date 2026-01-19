def f_c(f):
    return 5*(f-32)/9

f = int(input("enter temp: "))
c = f_c(f)
print(f"{round(c, 2)}degree c")