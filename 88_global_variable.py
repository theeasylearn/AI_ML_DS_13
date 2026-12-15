balance = 100000
def updateBalance(amount):
    global balance 
    balance = balance + amount 


amount = int(input("Enter amount to deposit or withdraw from bank"))
updateBalance(amount)
print("Balance after updation ",balance)
