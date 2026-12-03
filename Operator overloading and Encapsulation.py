
## Operator overloading
##class NewInt:
##    def __init__(self,var):
##        self.var=var
##
##    def __add__(self,var2):
##        return "Nahi dunga"
##
##    def __mul__(self,var2):
##        return self.var - 1000
##
##
##a=NewInt(5)
##
##print(a+2)
##
##print(a*4)
##
##print(5*2)




## Encapsulation


class BankAccount:
    bname="Sbi"             #public
    _roi=6                  #protected
    __money="Andha paisa"   #private


    def __init__(self,acc,bal,pin):
        self.acc=acc
        self.bal=bal
        self.__pin=pin



class Savings(BankAccount):
    pass


s1=Savings("Prajwal",7000000,3333)
print(s1.bname)
print(s1._roi)
##print(s1.__money)

print(BankAccount.__money)




















    
