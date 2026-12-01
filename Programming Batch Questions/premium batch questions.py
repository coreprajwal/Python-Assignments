##n=10
##
##res=1
##for i in range(2,n+1):
##    val=i**2
##    if i%2==1:
##        res-=val
##    else:
##        res+=val
##
##print(res)


##s='power star'
##vowels='aeiouAEIOU'
##ls=s.split(" ")
##res={}
##for word in ls:
##    vcount=0
##    for j in word:
##        if j in vowels:
##            vcount+=1
##        res[word]=vcount
##
##print(res)




n=97

res=n
ls=[]
count=0

while  not (res==1 or res==4):
    print("Original res:",res)
    current_res=0
    temp=res
    
    while temp:
        digit=temp%10
        current_res+=digit**2
        temp=temp//10
    
    res=current_res
    print("After loop res:",res)
    count+=1

if res==1:
    print("Happy number")
else:
    print("Not a happy number")



    















##n = 6
##res = 0
##for i in range(1,n+1):
##    print(i**2)
##    if i%2:
##        res-=(i**2)
##    else:
##        res+=(i**2)
##print(res)



##s = "power star"
##l = s.split()
##d = {}
##for i in l:
##    count = 0
##    for j in i:
##        if j in "aeiou":
##            count +=1
##    d[i] = count
##print(d)




##n = 95
##while not(n==1 or n==4):
##    temp= 0
##    for i in str(n):
##        temp+= (int(i))**2
##    n=temp
##print(n)
