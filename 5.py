import math
a=int(input())
y=a/365
w=(a%365)/7
d=(a%365)%7
print(math.floor(y),math.floor(w),d)
