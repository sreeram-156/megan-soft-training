# Without lambda (verbose for a one-time rule)

def get_score(student):
    return student["score"]
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92}
]
sorted(students, key=get_score)
 
# With lambda (clean and idiomatic)
sorted(students, key=lambda s: s["score"])


# 1. Employee Salary Calculation
employees = [
    {"name": "Sreeram", "salary": 30000}, 
    {"name": "Mahesh", "salary": 40000},
    {"name": "Surya", "salary": 50000}
]
annual_salaries = list(
    map(lambda emp: {
        "name": emp["name"], 
        "annual_salary": emp["salary"] * 12
    }, employees)
)
print("Annual Salaries: ")
for employee in annual_salaries:
    print(employee)



# 2. E-Commerce Discount Calculation 
products = [
    {"name": "Laptop", "price": 50000}, 
    {"name": "Mouse", "price": 1000}, 
    {"name": "Keyboard", "price": 2000}
]
discounted_products = list(
    map(lambda product: {
        "name": product["name"], 
        "discounted_price": product["price"] * 0.90
    }, products)
)
print("Discounted Products: ")
for product in discounted_products:
    print(product)


# 3. Student Result Filtering
students = [
    {"name": "Sreeram", "marks": 85}, 
    {"name": "Mahesh", "marks": 45}, 
    {"name": "Surya", "marks": 75}, 
    {"name": "Srinivas", "marks": 35}
]
passed_students = list(
    filter(lambda student: student["marks"] >= 60, students)
)
print("Passed Students: ")
for student in passed_students:
    print(student)



# 4. Employee Salary Sorting 
employees = [
    {"name": "Sreeram", "salary": 30000}, 
    {"name": "Mahesh", "salary": 50000}, 
    {"name": "Surya", "salary": 40000}
]
sorted_employees = sorted(
    employees, 
    key = lambda employee: employee["salary"],
    reverse = True
)
print("Employees Sorted by Salary: ")
for employee in sorted_employees:
    print(employee)



# 5. Banking Transaction Processing
from functools import reduce
transactions = [
    {"type": "deposit", "amount": 10000}, 
    {"type": "withdrawal", "amount": 3000}, 
    {"type": "deposit", "amount": 5000}, 
    {"type": "deposit", "amount": 2000}
]
deposits = list(
    filter(lambda transaction: transaction["type"] == "deposit", 
           transactions)
)
total_deposits = reduce(
    lambda total, transaction: total + transaction["amount"],  
    deposits, 
    0
)
print("Deposit Transactions: ")
for transaction in deposits:
    print(transaction)
print("Total Deposits: ", total_deposits)