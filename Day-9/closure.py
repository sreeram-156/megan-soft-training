# def make_greeter(greeting_word):      # Outer function (packs the lunchbox)

#     def say_hi(name):                 # Inner function (carries the lunchbox)

#         print(f"{greeting_word}, {name}!")

#     return say_hi                     # Returns the inner function
 
# morning_hi = make_greeter("Good morning")

# evening_hi = make_greeter("Good evening")
 
# morning_hi("Prasanna")   # Good morning, Prasanna!

# evening_hi("Harshitha")  # Good evening, Harshitha!
 

# 1. Employee Salary Bonus
# def bonus_calculator(bonus):
#     def calculate(salary):
#         return salary + (salary * bonus / 100)
#     return calculate 
# manager = bonus_calculator(20)
# developer = bonus_calculator(10)
# print(manager(50000))
# print(developer(40000))

# 2. Product Discount Calculator
# def discount_calculator(discount):
#     def calculate(price):
#         return price - (price * discount / 100)
#     return calculate 
# premium = discount_calculator(20)
# regular = discount_calculator(10)
# print(premium(1000))
# print(regular(1000))

# 3. Bank Account Balance 
# def bank_account(balance):
#     def deposit(amount):
#         nonlocal balance 
#         balance += amount 
#         return balance 
#     return deposit 
# account = bank_account(5000)
# print(account(1000))
# print(account(2000))
# print(account(3000))

# 4. ATM Withdrawal System
# def atm_account(balance):
#     def withdraw(amount):
#         nonlocal balance 
#         if amount <= 0:
#             return "Invalid withdrawal amount"
#         if amount <= balance:
#             balance -= amount 
#             return f"Remaining balance: {balance}"
#         else:
#             return "Insufficient Balance"
#     return withdraw
# account = atm_account(10000)
# print(account(2000))
# print(account(3000))
# print(account(6000))
# print(account(1000))

# 5. Student Marks Tracker
def student_marks(total):
    def add_marks(marks):
        nonlocal total
        total += marks 
        return total 
    return add_marks
student = student_marks(0)
print(student(85))
print(student(90))
print(student(78))
print(student(92))