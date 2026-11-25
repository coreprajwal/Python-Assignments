#Create a class bank constructor creating


class bank:

    def __init__(self,account_number,pin,balance):
        self.account_number=account_number
        self.pin=pin
        self.balance=balance
        print("Your accoun_number:",account_number,"with balance:",balance,"got created\n")

   
    def deposit(self,pin,deposit_amount):
        if pin==self.pin:
            self.balance+=deposit_amount
            print("Updated balance:",self.balance)
        else:
            print("Withdraw failed: Wrong pin!!\n")



class savings(bank):
    def withdraw(self,pin,ammount):
        if self.balance>=ammount>0 and self.pin==pin:
            self.balance-=ammount
            print("Updated balance:",self.balance)
        else:
            print("Put valid ammount")


b1=bank(1234,2288,5000)

b1.deposit(2256,1000)

s1=savings("prajwal",8888,5000)
s1.withdraw(8888,7000)
