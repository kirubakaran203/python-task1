a=int(input())
r=0
o=a
while(a!=0):
    c=a%10
    a=a//10
    r=r+c**3
if r==o:
    print("it is Armstrong")
else:
    print("not a Armstrong")