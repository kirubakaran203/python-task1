a=input("enter circle/ rectangle:")
if(a=="circle"):
    r=float(input("radius:"))
    print("area:" ,3.14*r*r)
    print("circumfrance:",2*3.14*r)
else:
    l=float(input("length:"))
    b=float(input("breath:"))
    print("area:",l*b)
    print("perimeter:",2*(l+b))