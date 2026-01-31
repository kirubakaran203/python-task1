n = int(input("Enter number: "))
d = int(input("Enter digit to count: "))

count = 0

while n > 0:
    if n % 10 == d:
        count += 1
    n = n // 10

print(count)
