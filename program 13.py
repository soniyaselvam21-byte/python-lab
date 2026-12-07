n = int(input("Number kudu: "))

i = 2
is_prime = True

while i < n:
    if n % i == 0:
        is_prime = False
        break
    i = i + 1

if n <= 1:
    print("Not Prime")
elif is_prime:
    print("Prime Number")
else:
    print("Not Prime")
