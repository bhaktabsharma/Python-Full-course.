marks1 = int(input("Enter your marks 1 : "))
marks2 = int(input("Enter your marks 2 : "))
marks3 = int(input("Enter your marks 3 : "))

total_percentage = (100*(marks1 + marks2 + marks3))/300

if(total_percentage>=40):
    print("very good:", total_percentage)
else:
    print("is saal tumhara nahi ho payega:", total_percentage)