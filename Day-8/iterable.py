# books = ["Page 1", "Page 2", "Page 3"]   # Iterable (the book)
 
# bookmark = iter(books)                   # Iterator (starts BEFORE Page 1)
 
# print(next(bookmark))   # Gives "Page 1"  (bookmark moves to Page 1)
# print(next(bookmark))   # Gives "Page 2"  (bookmark moves to Page 2)
# print(next(bookmark))   # Gives "Page 3"  (bookmark moves to Page 3)
# print(next(bookmark))   # Nothing left! Raises StopIteration


# 1. Processing Large Employee Datasets
# employees = [
#     {"name": "Sreeram", "salary": 60000},
#     {"name": "Rahul", "salary": 40000},
#     {"name": "Priya", "salary": 55000}, 
#     {"name": "Anjali", "salary": 35000}
# ]
# emp_iter = iter(employees)
# while True:
#     try:
#         emp = next(emp_iter)
#         if emp["salary"] > 50000:
#             print(emp["name"], emp["salary"])
#     except StopIteration:
#         break

# # 2. Bank Transaction Processing
# transactions = [
#     {"id": 101, "amount": 5000},
#     {"id": 102, "amount": 15000},
#     {"id": 103, "amount": 8000},
#     {"id": 104, "amount": 25000},
#     {"id": 105, "amount": 12000}
# ]
# transaction_iter = iter(transactions)
# while True:
#     try:
#         transaction = next(transaction_iter)
#         if transaction["amount"] > 10000:
#             print(transaction)
#     except StopIteration:
#         break


# # 3. Students Entering an Exam Hall
# students = ["Sreeram", "Rahul", "Priya", "Anjali", "Mahesh"]
# student_iter = iter(students)
# print(next(student_iter))
# print(next(student_iter))
# print(next(student_iter))
# print(next(student_iter))
# print(next(student_iter))


# # 4. Online Shopping Order Delivery
# orders = [
#     {"id": 101, "status": "Pending"}, 
#     {"id": 102, "status": "Delivered"}, 
#     {"id": 103, "status": "Pending"}, 
#     {"id": 104, "status": "Delivered"},
#     {"id": 105, "status": "Pending"}
# ]
# order_iter = iter(orders)
# while True: 
#     try:
#         order = next(order_iter)
#         if order["status"] == "Pending":
#             print(order["id"])
#     except StopIteration:
#         break


# # 5. ATM Dispensing Cash
# notes = [500, 500, 500, 500, 500]
# note_iter = iter(notes)
# amount = 0
# while amount < 1500:
#     try:
#         note = next(note_iter)
#         amount += note 
#         print("Dispensed: ", note)
#     except StopIteration:
#         print("No more notes available")
#         break 
# print("Total Amount: ", amount)

# students = ["Sreeram", "Rahul", "Priya", "Anjali", "Mahesh"]
# student = iter(students)
# print(next(student))
# print(next(student))
# print(next(student))

# employees = [
#     {"name": "Sreeram", "salary": 60000},
#     {"name": "Rahul", "salary": 40000},
#     {"name": "Priya", "salary": 55000},
#     {"name": "Anjali", "salary": 35000},
#     {"name": "Mahesh", "salary": 70000}
# ]
# employee = iter(employees)
# for emp in employee:
#     if emp["salary"] > 50000:
#         print(emp["name"])

# transactions = [
#     {"id": 101, "amount": 5000},
#     {"id": 102, "amount": 15000},
#     {"id": 103, "amount": 8000},
#     {"id": 104, "amount": 25000},
#     {"id": 105, "amount": 12000}
# ]
# transaction = iter(transactions)
# while True:
#     try:
#         bank = next(transaction)
#         if bank["amount"] > 10000:
#             print(bank["id"])
#     except StopIteration:
#         break

# orders = [
#     {"id": 101, "status": "Pending"},
#     {"id": 102, "status": "Delivered"},
#     {"id": 103, "status": "Pending"},
#     {"id": 104, "status": "Cancelled"},
#     {"id": 105, "status": "Pending"}
# ]
# order = iter(orders)
# while True:
#     state = next(order, None)
#     if state is None:
#         break 
#     elif state["status"] == "Pending":
#         print(state["id"])


# employees = [
#     {"name": "Sreeram", "salary": 60000},
#     {"name": "Rahul", "salary": 40000},
#     {"name": "Priya", "salary": 55000},
#     {"name": "Anjali", "salary": 35000},
#     {"name": "Mahesh", "salary": 45000}
# ]
# employee = iter(employees)
# while True:
#     emp = next(employee, None)
#     if emp is None:
#         break 
#     elif emp["salary"] < 50000:
#         final_salary = emp["salary"] * 1.10
#     else: 
#         final_salary = emp["salary"]
#     print(emp["name"], final_salary)

# products = [
#     {"name": "Laptop", "stock": 15},
#     {"name": "Mouse", "stock": 3},
#     {"name": "Keyboard", "stock": 8},
#     {"name": "Monitor", "stock": 2},
#     {"name": "Headphones", "stock": 12}
# ]
# product = iter(products)
# result = []
# while True:

#     prod = next(product, None)
#     if prod is None:
#         break
#     elif prod["stock"] < 10:
#         add_stock = prod["stock"] + 20
#     else:
#         add_stock = prod["stock"]
#     result.append(
#         {"name": prod["name"], "stock": add_stock}
#     )
# print(result)

# students = [
#     {"name": "Sreeram", "marks": 92},
#     {"name": "Rahul", "marks": 65},
#     {"name": "Priya", "marks": 85},
#     {"name": "Anjali", "marks": 45},
#     {"name": "Mahesh", "marks": 78}
# ]
# student = iter(students)
# result = []
# while True:
#     stud = next(student, None)
#     if stud is None:
#         break
#     elif stud["marks"] >= 90:
#         grade = "A"
#     elif stud["marks"] >= 75:
#         grade = "B"
#     elif stud["marks"] >= 50:
#         grade = "C"
#     else:
#         grade = "F"
#     result.append(
#         {"name": stud["name"], "grade": grade}
#     )
# print(result)

# employees = [
#     {"name": "Sreeram", "salary": 60000, "rating": 4.8},
#     {"name": "Rahul", "salary": 40000, "rating": 3.5},
#     {"name": "Priya", "salary": 55000, "rating": 4.2},
#     {"name": "Anjali", "salary": 35000, "rating": 2.8},
#     {"name": "Mahesh", "salary": 70000, "rating": 4.9}
# ]
# employee = iter(employees)
# result = []
# while True:
#     emp = next(employee, None)
#     if emp is None:
#         break
#     elif emp["rating"] >= 4.5:
#         bonus = emp["salary"] * 0.2
#         final_salary = emp["salary"] + bonus
#     elif emp["rating"] >= 4.0:
#         bonus = emp["salary"] * 0.15
#         final_salary = emp["salary"] + bonus 
#     elif emp["rating"] >= 3.0:
#         bonus = emp["salary"] * 0.1
#         final_salary = emp["salary"] + bonus 
#     else:
#         bonus = 0
#         final_salary = emp["salary"] + bonus 
#     result.append(
#         {"name": emp["name"], "bonus": bonus, "final_salary": final_salary}
#     )
# print(result)

# class EvenNumbers:
#     def __init__(self):
#         self.num = 2
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.num <= 10:
#             result = self.num 
#             self.num += 2
#             return result
#         else:
#             raise StopIteration
# obj = EvenNumbers()
# for num in obj:
#     print(num)

# class EmployeeIDGenerator:
#     def __init__(self):
#         self.emp_id = 1001
#     def __iter__(self):
#         return self 
#     def __next__(self):
#         if self.emp_id <= 1005:
#             result = self.emp_id 
#             self.emp_id += 1
#             return result
#         else:
#             raise StopIteration
# obj = EmployeeIDGenerator()
# for num in obj:
#     print(num)



# class ProductDiscount:
#     def __init__(self, products):
#         self.products = products 
#         self.index = 0 
#     def __iter__(self):
#         return self 
#     def __next__(self):
#         if self.index < len(self.products):
#             product = self.products[self.index]
#             discounted_price = product["price"] * 0.90
#             self.index += 1
#             return {
#                 "name": product["name"],
#                 "discounted_price": discounted_price
#             }
#         else:
#             raise StopIteration
# products = [
#     {"name": "Laptop", "price": 60000},
#     {"name": "Mouse", "price": 1000},
#     {"name": "Keyboard", "price": 2500},
#     {"name": "Monitor", "price": 15000}
# ]
# obj = ProductDiscount(products)
# for product in obj:
#     print(product)

names = ["Ram", "Sam", "John"]

it = enumerate(names)

print(next(it))  
print(next(it)) 

names = ["Ram", "Sam"]
salaries = [30000, 40000]

it = zip(names, salaries)

print(next(it))  
print(next(it))  

nums = [1, 2, 3]

it = map(lambda x: x * 2, nums)

print(next(it))  
print(next(it))  

nums = [10, 15, 20, 25]

it = filter(lambda x: x > 15, nums)

print(next(it))  
print(next(it))  
