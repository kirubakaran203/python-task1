def fun(a):
    fac=1
    for i in range(1,a+1):
        fac=fac*i
    return fac
a = int(input())
n=a
s=0
while(a!=0):
    t=a%10
    a=a//10
    s=s+fun(t)
if s==n:
    print("strong")
else:
    print("not strong")