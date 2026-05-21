
#Create a program that asks the user to enter their name and their age. 
#Print out a message addressed to them that tells them the year that they will turn 100 years old.

a=input("enter the your name: ")
b=int(input("enter your current age:"))
current_year=2025 
year_100=current_year+(100-b)
print(f"hello {a},you will turn 100 year old int the year {year_100}")

"""num = int(input("Enter a number: "))

if num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")"""

"""# Program to compare three numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print(f"{a} is greater than {b} and {c}")
elif a < b and a < c:
    print(f"{a} is less than {b} and {c}")
else:
    print(f"{a} is in between {b} and {c}")
"""

"""# Program for arithmetic operations

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Choose operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter choice (1/2/3/4): "))

if choice == 1:
    print("Result =", num1 + num2)
elif choice == 2:
    print("Result =", num1 - num2)
elif choice == 3:
    print("Result =", num1 * num2)
elif choice == 4:
    if num2 != 0:
        print("Result =", num1 / num2)
    else:
        print("Division by zero not allowed")
else:
    print("Invalid choice")
"""


#2nd practical start from here

# Print 5x5 square of stars

"""for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()  # move to next line"""

#Multiplication tables from 10 to 15

"""for i in range(10,16):
    print(f"\n multiplication table of {i}")
    for j in range(1,11):
        print(f"{i} x{j}={i*j}")"""
#Armstrong number check
"""num=input("enter the number")
n=len(num)
if int (num)==sum(int(d)**n for d in num):
    print("it is a amstrong")
else:
    print("it is not a amstrong")"""
#check palindrome code

"""num=(input("enter the num:"))


if num==num[::-1]:
    print(num,"is a palindrome")
else:
    print(num,"is not a plaindrome5")""" 


#Write a program to add 10 consecutive odd numbers starting from 31 using the while loop.
"""total=0
for i in range(31,31+2*10,2):
    print(i)
    total=total+i
print(total) """      

#

#Write a program to find the sum of the digits of a given number. 


"""num=input("enter the number")
total=0
for ch in num:
    total=total+int(ch)
print("sum of digit is:",total)"""    
#Write a program to read a number from a user and print the reverse order of the number. 
"""num=input("enter the num")
reverse=num[::-1]
print("reverse number is",reverse)"""
#odd number from 50 to 70 and there sqaure addition
"""sum = 0

print("Odd numbers from 50 to 70 are:")

for i in range(51, 71, 2):   # direct odd numbers par loop
    print(i)
    sum =sum+ i * i             # square ko sum me add kar diya

print("Sum of squares =", sum)"""

#fibonacci series
"""n = int(input("Enter limit: "))
a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b"""






