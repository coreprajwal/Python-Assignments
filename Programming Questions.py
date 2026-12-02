# find 2nd largest

##a= [54,12,float('-inf'),20]
##
##if len(a)>1:
##    largest=a[0]
##    for i in a:
##        if i> largest:
##            largest=i
##
##    sec=None
##    for i in a:
##        if sec!=None and largest>i>sec:
##            sec=i
##        if sec==None and i<largest:
##            sec=i
##    print(largest)
##    print(sec)



##a=[4,float('-inf')]
##
##if a:
##    largest=float('-inf')
##    s_largest=float('-inf')
##    for i in a:
##        if i>largest:
##            s_largest=largest
##            largest=i
##        elif largest>i>s_largest:
##            s_largest=i
##            
##else:
##    print("Empty")



##m1=[[1,2,3],[1,2,4],[4,5,6]]
##m2=[[9,7,5],[15,96,4],[1,29,4]]
##
##
##
##def isValid(m1,m2):
##    if len(m1)==len(m2):
##
##        l=len(m1[0])
##        
##        for i in range(len(m1[0])):
##            if not(len(m1[i])==l and len(m2[i])==l):
##                return False
##            
##        return True
##    else:
##        return False
##
##print(isValid(m1,m2))
##
##
##
##if isValid(m1,m2):
##    res=[]
##    for i in range(len(m1)):
##        res.append([])
##        for j in range(len(m1[0])):
##            res[i].append(m1[i][j]+m2[i][j])
##    print(res)
##else:
##    print("Invalid matrix")


##a=int(input("Enter a:"))
##b=int(input("Enter b:"))
##c=int(input("Enter c:"))
##
##
##if a>0 and b>0 and c>0:
##    if a+b>c and b+c>a and c+a>b:
##        if a==b==c:
##            print("Equilateral")
##        elif a==b or b==c or c==a:
##            print("Isoscelace")
##        else:
##            print("Scaler")
##    else:
##        print("Invalid triangle")
##
##else:
##    print("Put positive lengths")

# WAP to validate given date



##d=int(input("Enter d:"))
##m=int(input("Enter m:"))
##y=int(input("Enter y:"))
##
##em=[1,3,5,7,8,10,12]
##
##
##
##if 0<m<=12 or 0<y:
##    if m==2:
##        if (y%4==0 and y%100!=0) or y%400==0:
##            if 0<d<=28:
##                print("Valid date leap year")
##            else:
##                print("Invalid leap year date ")
##        else:
##            if 0<d<=27:
##                print("Valid non leap feb date")
##            else:
##                print("not valid date for 2nd month (non leap year)")
##                
##    elif m in em:
##        if 0<d<=31:
##            print("valid date for non-leap and em month")
##        else:
##            print("Not valid date for non-leap year and em month")
##    else:
##        if 0<d<=30:
##            print("Valid date for non-leap year and non em month")
##        else:
##            print("Its not valid date , not between 0-30")
##else:
##    print("Not valid year or month")
                





##d=int(input("Enter d:"))
##m=int(input("Enter m:"))
##y=int(input("Enter y:"))
##
##em=[1,3,5,7,8,10,12]
##
##def isvalid(d,end):
##    if 0<d<=end:
##        return "Valid"
##    return "Invalid"
##
##
##if 0<m<=12 or 0<y:
##    if m==2:
##        if (y%4==0 and y%100!=0) or y%400==0:
##            print(isvalid(d,29))
##        else:
##            print(isvalid(d,28))
##                
##    elif m in em:
##        if 
##        else:
##            print("Not valid date for non-leap year and em month")
##    else:
##        if 0<d<=30:
##            print("Valid date for non-leap year and non em month")
##        else:
##            print("Its not valid date , not between 0-30")
##else:
##    print("Not valid year or month")





##n=int(input("Enter number:"))
##res=0
##
##for i in range(1,n):
##    if n%i==0:
##        res+=i
##if res==n:
##    print("Its a perfect number")
##else:
##    print("Its not a perfect number")



##def isarmstrong(n):
##    d=len(str(n))
##    res=0
##    for i in str(n):
##        res+=int(i)**d
##
##    return res==n
##
##
##def isstrong(n):
##    pass
##
##n=10
##count=0
##arm=0
##i=1
##
##while count<n:
##    if isarmstrong(i):
##        count+=1
##        arm=i
##
##    i+=1
##
##print(   arm)






##n=5
##for i in range(1,n+1):
##    print("*"*i)
##
##
##for i in range(1,n+1):
##
##    for j in range(i):
##        print("*",end="")
##    print()

##n=5
##for i in range(1,n+1):
##    for k in range(n-i):
##        print(" ",end="")
##    for j in range(i):
##        print("* ",end="")
##    
##
##    print()


    
##n=4
##base=65
##
##for i in range(1,n+1):
##
##    for m in range(n-i):
##        print(f" {m}",end="")
##        
##    for j in range(i):
##        print(chr(base+j)+" ",end="")
##        
##    for k in range(i-1,i,-1):
##        print(chr(base+k)+" ",end="")
##        
##    print()
    





##n=4
##count=0
##temp=1
##
##while count<n:
##    for i in range(n-count):
##        print(" ",end="")
##    for i in range(temp):
##        print("*",end="")
##    print()
##    count+=1
##    temp+=2
    

#print sqaure pattern

##n=7
##
##for i in range(1,n+1):
##    for j in range(n):
##        if j in [1,n]:
##            print("*",end="")
##        elif i in [1,n]:
##            print("*",end="")
##        else:
##            if i==j or j==(n+1-i):
##                print("*",end="")
##        
##            else:
##                print(" ",end="")
##            
##    print()


# print chess board


w='''|_|'''

b='  '


n=8
for i in range(n):
    for j in range(n):
        if (i+j)%2==0:
            print(w,end="")
        else:
            print(b,end="")
    print()










































