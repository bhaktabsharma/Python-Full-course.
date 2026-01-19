p1 = "this is good"
p2 = "buy now"
p3 = "bit you"
p4 = "light"

massage = input("Enter your massage : ")

if((p1 in massage) or (p2 in massage) or (p3 in massage) or (p4 in massage)):
    print("This massage is spam")
else:
    print("No spam")