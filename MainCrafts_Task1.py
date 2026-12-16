MainCrafts Task 1 
# 1. Sum of Two Numbers

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = num1 + num2

print("Sum =", result)


# 2. Odd or Even Checker

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. Factorial Calculation

num = int(input("Enter a number: "))
fact = 1

if num < 0:
    print("Factorial is not defined")
else:
    for i in range(1, num + 1):
        fact = fact * i

    print("Factorial =", fact)


# 4. Fibonacci Sequence

n = int(input("Enter number of terms: "))

a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print()


# 5. String Reverse

text = input("Enter a string: ")

reverse = text[::-1]

print("Reversed String:", reverse)


# 6. Palindrome Check

text = input("Enter a word: ")

if text.lower() == text[::-1].lower():
    print("Palindrome")
else:
    print("Not a Palindrome")


# 7. Leap Year Check

year = int(input("Enter a year: "))

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# 8. Armstrong Number

num = int(input("Enter a number: "))

if num < 0:
    print("Not an Armstrong Number")
else:
    order = len(str(num))
    total = 0

    for digit in str(num):
        total += int(digit) ** order

    if num == total:
        print("Armstrong Number")
    else:
        print("Not an Armstrong Number")
    
