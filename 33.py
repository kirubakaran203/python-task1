a=int(input())
r=0
o=a
while(a!=0):
    c=a%10
    a=a//10
    r=r*10+c
if r==o:
    print("it is palindrome")
else:
    print("not a palindrome")