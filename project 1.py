import random

n = int(input("Enter the maximum number: "))

i = random.randint(1, n)
j = random.randint(1, n)

print("First number:", i)


if i == j:
    print("Win")
else:
    print("Lose")