##a=lambda n: "Even" if n%2==0 else "False"
##
##print(a(20))
##
##print(a(1))
##
##
##def get_addition(n):
##    return n+10
##
##
##b=get_addition
##
##print(b(10))


#Wap to check whether given number is palindrome or not
##i=input("Enter string:")
##
##a= lambda x: "Palindrome" if x==x[::-1] else "Not a palindrome"
##
##print(a(i))


# to find the largest number amoung 3 numbers

largest= lambda a,b,c: (f"{a} is largest") if (a>b and a>c) else ( (f"{b} is greater") if (b>a and b>c) else (f"{c} is greater"))
print(largest(3,5,9))




















