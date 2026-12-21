# Check whether a number is positive or negative
number = int(input("Enter a number: "))
if (number > 0):
    print("Number is positive")
elif (number < 0):
    print("Number is negative")
else:
    print("Zero")

# Check vote eligibility.
age = int(input("Enter your age: "))
if (age >= 18):
    print("Eligible to vote")
else:
    print("Not eligible to vote")

# Student grade calculation
marks = int(input("Enter your marks: "))
if (marks >= 90):
    print("Grade A")
elif (marks >= 75):
    print("Grade B")
elif (marks >= 60):
    print("Grade C")
elif (marks >= 40):
    print("Grade D")
else:
    print("Fail")

# Check Login Credentials
username = input("Enter username: ")
password = input("Enter password: ")
if (username == "admin"):
    if (password == "12345"):
        print("Login successful")
    else:
        print("Invalid password")
else:
    print("Invalid username")

# ATM Withdrawal System
balance = 10000

amount = int(input("Enter withdrawal amount: "))
if (amount > 0):
    if (amount <= balance):
        balance -= amount
        print("Withdrawal Successful")
        print("Remaining Balance: ", balance)
    else:
        print("Insufficient Balance")
else:
    print("Invalid withdrawal amount")

# Leap year or not

year = int(input("Enter year: "))
if (year % 400) == 0:
    print("Leap Year")
elif (year % 100) == 0:
    print("Not a leap year")
elif (year % 4) == 0:
    print("Leap year")
else:
    print("Not a leap year")