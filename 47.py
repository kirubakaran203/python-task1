a = int(input())
while(a!=0):
    t=a%10
    a=a//10
    s=s+t
if s%t==0:
    print("harshed")
else:
    print("not harshed")
