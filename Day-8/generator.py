# def make_numbers():

#     print("  [Step A] Function woke up! Preparing 1...")

#     yield 1
 
#     print("  [Step B] Function resumed! Preparing 2...")

#     yield 2
 
#     print("  [Step C] Function resumed! Preparing 3...")

#     yield 3
 
#     print("  [Step D] No more yields left!")
 
# # 1. Calling the function does NOT run a single line inside it!

# gen = make_numbers()

# print("Generator created:", gen)
 
# # 2. First next() -> runs until the FIRST yield, then FREEZES

# print("Got:", next(gen))
 
# # 3. Second next() -> wakes up AFTER yield 1, runs until yield 2, then FREEZES

# print("Got:", next(gen))
 
# # 4. Third next() -> wakes up AFTER yield 2, runs until yield 3, then FREEZES

# print("Got:", next(gen))
 

# # List Comprehension — EAGER (builds ALL items right now, uses lots of RAM)
# squares_list = [x * x for x in range(1_000_000)]
 
# # Generator Expression — LAZY (does NOT calculate anything yet, uses ~200 bytes)
# squares_gen = (x * x for x in range(1_000_000))

# import sys
 
# # List Comprehension (Eager — builds all 1,000,000 items in RAM immediately)
# list_comp = [x * x for x in range(100)]
 
# # Generator Expression (Lazy — builds a tiny recipe object, ~200 bytes!)
# gen_expr = (x * x for x in range(100))
 
# print("List size (bytes):", sys.getsizeof(list_comp))  # ~8,448,728 bytes (~8.4 MB)
# print("Gen size  (bytes):", sys.getsizeof(gen_expr))   # ~200 bytes!
# print(list_comp)
# print(gen_expr)
# print(next(gen_expr))
# print(next(gen_expr))


# 1. Employee Salary Processing
employees = [
    {"name": "Sreeram", "salary": 60000},
    {"name": "Rahul", "salary": 40000},
    {"name": "Priya", "salary": 55000},
    {"name": "Anjali", "salary": 35000}, 
    {"name": "Mahesh", "salary": 70000}
]
def high_salary_employees(employees):
    for emp in employees:
        if emp["salary"] > 50000:
            yield emp 
result = high_salary_employees(employees)
for emp in result:
    print(emp)

# 2. Bank Transaction Processing
transactions = [
    {"id": 101, "amount": 2000, "status": "Success"},
    {"id": 102, "amount": 5000, "status": "Failed"}, 
    {"id": 103, "amount": 8000, "status": "Success"},
    {"id": 104, "amount": 15000, "status": "Pending"}, 
    {"id": 105, "amount": 3000, "status": "Success"}
]
def successful_transactions(transactions):
    for transaction in transactions:
        if transaction["status"] == "Success":
            yield transaction
result = successful_transactions(transactions)
for transaction in result:
    print(transaction)

# 3. E-Commerce Order Processing
orders = [
    {"order_id": 101, "amount": 12000},
    {"order_id": 102, "amount": 4000},
    {"order_id": 103, "amount": 8000},
    {"order_id": 104, "amount": 15000}
]
def process_orders(orders):
    for order in orders:
        amount = order["amount"]
        if amount >= 10000:
            discount = 0.20
        elif amount >= 5000:
            discount = 0.10
        else:
            discount = 0
        final_amount = amount - (amount * discount)
        yield {
            "order_id": order["order_id"],
            "final_amount": final_amount
        }
result = process_orders(orders)
for order in result:
    print(order)

# 4. Student Scholarship Eligibility
students = [
    {"name": "Sreeram", "marks": 90, "income": 300000},
    {"name": "Rahul", "marks": 75, "income": 200000},
    {"name": "Priya", "marks": 95, "income": 500000}, 
    {"name": "Anjali", "marks": 88, "income": 350000}
]
def scholarship_students(students):
    for student in students:
        if student["marks"] >= 85 and student["income"] <= 400000:
            yield student["name"]
result = scholarship_students(students)
for name in result:
    print(name)

# 5. Inventory Stock Monitoring
products = [
    {"name": "Laptop", "stock": 5},
    {"name": "Mouse", "stock": 25},
    {"name": "Keyboard", "stock": 8},
    {"name": "Monitor", "stock": 15},
    {"name": "USB Cable", "stock": 3}
]
def low_stock_products(products):
    for product in products:
        if product["stock"] < 10:
            yield product["name"]
result = low_stock_products(products)
for product in result:
    print(product)