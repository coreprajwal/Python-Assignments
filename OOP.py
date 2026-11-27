#Create a class bank constructor creating


##class bank:
##
##    def __init__(self,account_number,pin,balance):
##        self.account_number=account_number
##        self.pin=pin
##        self.balance=balance
##        print("Your accoun_number:",account_number,"with balance:",balance,"got created\n")
##
##   
##    def deposit(self,pin,deposit_amount):
##        if pin==self.pin:
##            self.balance+=deposit_amount
##            print("Updated balance:",self.balance)
##        else:
##            print("Withdraw failed: Wrong pin!!\n")
##
##
##
##class savings(bank):
##    def withdraw(self,pin,ammount):
##        if self.balance>=ammount>0 and self.pin==pin:
##            self.balance-=ammount
##            print("Updated balance:",self.balance)
##        else:
##            print("Put valid ammount")
##
##
##b1=bank(1234,2288,5000)
##
##b1.deposit(2256,1000)
##
##s1=savings("prajwal",8888,5000)
##s1.withdraw(8888,7000)









##class bank:
##
##    def __init__(self,account_number,balance):
##        self.account_number=account_number
##        self.balance=balance
##        print("Your accoun_number:",account_number,"with balance:",balance,"got created\n")
##
##   
##    def deposit(self,deposit_amount):
##        if deposit_amount>0:
##            self.balance+=deposit_amount
##            print("Updated balance:",self.balance)
##        else:
##            print("Ammount not greater than 0rs")
##
##
##
##class savings(bank):
##    
##    def deposit(self,deposit_amount):
##        if deposit_amount>500:
####            bank.deposit(self,deposit_amount)
##            print("super:",super(),"super method callL:",super().deposit)
##            super().deposit(deposit_amount)
##        else:
##            print("Ammount not greater than 500rs\n")
##
##
##
##obj=bank("prajwal_bank",5000)
##obj.deposit(200)
##
##objs=savings("prajwal_savings",200)
##objs.deposit(600)


## multilevel 


class bankacc:
    def __init__(self,name,bal,pin):
        self.name=name
        self.bal=bal
        self.pin=pin

    def deposit(self,name,ammount,pin):
        if pin==self.pin:
            if ammount>0:
                self.bal+=ammount
                print("Updated Balance:",self.bal)
            else:
                print("Enter valid ammount according to balance")
        else:
            print("Invalid Pin!!")

    def withdraw(self,ammount,pin):
        if pin==self.pin:
            if self.bal>ammount>0:
                self.bal-=ammount
                return "Unpdated Balance:",self.bal
            else:
                return "Enter valid ammount"
        else:
             return "Invalid Pin!1"





class savings(bankacc):

    def deposit(self,ammount,pin):
        return super().deposit(name,ammount,pin) if ammount>500 else "Ammount not greater than 500"


class childAcc(savings):


    def __init__(self,name,bal,pin):
        self.iteration=0
        super().__init__(name,bal,pin)

    def update_transaction(self):
        if self.iteration>2:
            return False
        self.iteration+=1
        return True
        

    def deposit(self,ammount,pin):
        
        return super().deposit(ammount,pin) if update_transaction(self) else "Iterations exceeded"

    def withdraw(self,ammount,pin):
        
        return super().withdraw(ammount,pin) if update_transaction(self) else "Iterations exceeded"
            




c1=childAcc("Prajwal",5000,1288)
print(c1.deposit(1000,1288))
print(c1)




















