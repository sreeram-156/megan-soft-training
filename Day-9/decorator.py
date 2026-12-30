# def greet():

#     print("Hello, team!")
 
# # The wrapper (decorator)

# def add_banner(original_func):

#     def wrapper():

#         print("***** START *****")

#         original_func()          # Runs greet()

#         print("***** END *****")

#     return wrapper
 
# # Manually wrap greet

# greet = add_banner(greet)

# greet()
 

# Decorators Using Wrapper Functions 
# 1. Employee Attendance System
# def attendance_calculator(func):
#     def wrapper():
#         print("Attendance Started")
#         func()
#         print("Attendance Completed")
#     return wrapper 
# def employee():
#     print("Sreeram is Present")
# attendance = attendance_calculator(employee)
# attendance()


# 2. Online Order Processing
# def order_decorator(func):
#     def wrapper():
#         print("Order Processing Started")
#         func()
#         print("Order Processing Completed")
#     return wrapper 
# def place_order():
#     print("Laptop Order Placed")
# order = order_decorator(place_order)
# order()


# 3. Student Examination System
# def exam_decorator(func):
#     def wrapper():
#         print("Exam started")
#         func()
#         print("Exam submitted Successfully")
#     return wrapper 
# def student_exam():
#     print("Sreeram is writing the exam")
# exam = exam_decorator(student_exam)
# exam()


# Decorators Using Manual Wrapping
# 1. Employee Salary Processing
# def salary_decorator(func):
#     def wrapper():
#         print("Salary Processing Started")
#         func()
#         print("Salary Processing Completed")
#     return wrapper
# def calculate_salary():
#     print("Employee Salary: 50000")
# calculate_salary = salary_decorator(calculate_salary)
# calculate_salary()

# 2. Banking Transaction
# def transaction_decorator(func):
#     def wrapper():
#         print("Transaction Started")
#         func()
#         print("Transaction Completed")
#     return wrapper
# def transfer_money():
#     print("Transferred Rs. 5000")
# transfer_money = transaction_decorator(transfer_money)
# transfer_money()

# 3. Product Inventory
# def inventory_decorator(func):
#     def wrapper():
#         print("Inventory Update Started")
#         func()
#         print("Inventory Update Completed")
#     return wrapper
# def update_stock():
#     print("Laptop Stock Updated")
# update_stock = inventory_decorator(update_stock)
# update_stock()


# Decorators Using @ Syntax
# 1. Employee Login System
# def login_decorator(func):
#     def wrapper():
#         print("Login Started")
#         func()
#         print("Login Completed")
#     return wrapper
# @login_decorator
# def employee_login():
#     print("Welcome Sreeram")
# employee_login()

# 2. Food Delivery Application
# def delivery_decorator(func):
#     def wrapper():
#         print("Preparing Food")
#         func()
#         print("Order Ready for Delivery")
#     return wrapper 
# @delivery_decorator
# def food_order():
#     print("Pizza Order Confirmed")
# food_order()

# 3. Data Engineering ETL Pipeline
# def etl_decorator(func):
#     def wrapper():
#         print("ETL Pipeline Started")
#         func()
#         print("ETL Pipeline Completed")
#     return wrapper 
# @etl_decorator
# def extract_data():
#     print("Extracting Data from Database")
# extract_data()