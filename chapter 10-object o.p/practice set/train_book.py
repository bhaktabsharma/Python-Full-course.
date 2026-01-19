from random import randint

class Train:

    def __init__(self, trainNo):
        self.trainNo = trainNo

    def bookTicket(self, fro, to):
        print(f"Ticket is booked and TrainNo is: {self.trainNo} form {fro} To {to}")

    def getstatus(self):
        print(f"TrainNo is: {self.trainNo} is running on time")

    def getfare(self, fro, to):
        print(f"Ticket fare in TrainNo is: {self.trainNo} form {fro} To {to} is {randint(222, 5555)}")


t = Train(45675)
t.bookTicket("kmg", "delhi")
t.getstatus()
t.getfare("kmg", "delhi")