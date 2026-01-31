a=int(input())
r=0
while(a!=0):
    c=a%10
    a=a//10
    r=r*10+c
print("the reverse :",r)