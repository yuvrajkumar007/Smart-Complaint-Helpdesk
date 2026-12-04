#day 05 - Nested Loops


for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

    # Number Triangle

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

    # Break Example

for i in range(1, 11):
    if i == 5:
        break
    print(i)

    # Continue Example

for i in range(1, 11):
    if i == 5:
        continue
    print(i)

    # Multiplication Table

num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)