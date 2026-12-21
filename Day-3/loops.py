# # For Loop

# # Numbers from 1 to 10
# for i in range(1, 11):
#     print(i)

# # Calculate the sum of numbers
# numbers = [10, 20, 30, 40, 50]
# sm = 0
# for i in numbers:
#     sm += i
# print(sm)

# # Display employee names
# employees = ["Ram", "Sita", "John", "David"]
# for emp in employees:
#     print("Employee: ", emp)

# # Multiplication Table

# number = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(number, "x", i, "=", number * i)

# # Count vowels in a string
# word = input("Enter a word: ")
# cnt = 0
# for ch in word:
#     if ch.lower() in "aeiou":
#         cnt += 1 
# print("Number of Vowels: ", cnt)


# While Loop

# Numbers from 1 to 10

i = 1
while (i < 11):
    print(i)
    i += 1

# Factorial of a number

number = int(input("Enter a number: "))
fact = 1
i = 1
while (i <= number):
    fact = fact * i 
    i += 1 
print(fact)

# Reverse a number
number = int(input("Enter a number: "))
rev = 0
while number > 0:
    digit = number % 10
    rev = rev * 10 + digit
    number = number // 10
print("Reversed Number: ", rev)

# Password Validation

correct_password = "python123"
while True:
    password = input("Enter Password: ")
    if (password == correct_password):
        print("Login successful")
        break
    else:
        print("Invalid password. Try again")

# ATM Menu

balance = 10000

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if (choice == 1):
        print("Balance: ", balance)
    elif (choice == 2):
        amount = int(input("Enter deposit amount: "))
        if (amount > 0):
            balance += amount 
            print("Amount deposited successfully")
        else:
            print("Invalid amount")
    elif (choice == 3):
        amount = int(input("Enter withdraw amount: "))
        if (0 < amount <= balance):
            balance -= amount 
            print("Withdraw successful")
        else:
            print("Invalid amount or Insufficient balance")
    elif (choice == 4):
        print("Thank You!")
        break 
    else:
        print("Invalid Choice")