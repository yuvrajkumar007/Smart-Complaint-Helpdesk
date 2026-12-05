
# Day 06 - Python Functions

# 1. Simple Function
def greet():
    print("Hello, Welcome to Python!")

greet()


# 2. Function with Parameters
def add(a, b):
    print("Addition:", a + b)

add(10, 20)


# 3. Function with Return
def multiply(a, b):
    return a * b

result = multiply(5, 4)
print("Multiplication:", result)


# 4. Function with Default Argument
def student(name, course="MCA"):
    print("Name:", name)
    print("Course:", course)

student("Yuvraj")
student("Rahul", "BCA")


# 5. Function to Check Even or Odd
def check_number(num):
    if num % 2 == 0:
        print(num, "is Even")
    else:
        print(num, "is Odd")

check_number(10)
check_number(7)


# 6. Function to Find Factorial
def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    return fact

print("Factorial:", factorial(5))


# 7. Function to Find Largest Number
def largest(a, b, c):
    return max(a, b, c)

print("Largest Number:", largest(10, 25, 15))
