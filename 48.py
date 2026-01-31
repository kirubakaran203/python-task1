i=int(input())
s=0
while(i!=0):
    a=i%10
    i=i//10
    if (a==2 or a==3 or a==5 or a==7)or (a!=1 and a%2!=0 and a%3!=0 and a%5!=0 and a%7!=0):
        s=s+a
        print(a)

    
print("sum:",s)
