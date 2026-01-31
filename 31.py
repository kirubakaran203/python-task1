a=int(input())
e=0
o=0
while(a!=0):

    c=a%10
    a=a//10
    if c%2==0:
        e=e+1
    else:
        o=o+1
        
print("the even count:",e)
print("the odd count:",o)
