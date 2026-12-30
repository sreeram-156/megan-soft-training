# def calculate_bonus(name, *bonuses):
#     total_salary = sum(bonuses)
#     result = {
#         "name": name, "total_salary": total_salary
#     }
#     return result
# print(calculate_bonus("Sreeram", 2000, 3000, 5000))
# print(calculate_bonus("Rahul", 1000, 2000))
# print(calculate_bonus("Priya", 5000))

# def create_employee(name, **details):
#     result = {
#         "name": name 
#     }
#     result.update(**details)
#     return result
# print(create_employee(
#     "Sreeram", 
#     department = "IT", 
#     salary = 50000, 
#     experience = 5
# ))

# def shopping_bill(customer, *prices, **details):
#     total = sum(prices)
#     if total > 5000:
#         discount = total * 0.1
#     final_amount = total - discount
#     result = {
#         "customer": customer,
#         "total": total,
#         "discount": discount, 
#         "final_amount": final_amount, 
#     }
#     result.update(details)
#     return result
# print(shopping_bill(
#     "Sreeram",
#     2000,
#     3000,
#     1500,
#     payment="UPI",
#     location="Hyderabad"
# ))

# def student_performance(name, *marks, **details):
#     total_marks = sum(marks)
#     average = total_marks/len(marks)
#     if average >= 90:
#         grade = "A"
#     elif average >= 75:
#         grade = "B"
#     elif average >= 50: 
#         grade = "C"
#     else:
#         grade = "Fail"
#     result = {
#         "name": name, 
#         "total": total_marks, 
#         "average": average, 
#         "grade": grade
#     }
#     result.update(**details)
#     return result
# print(student_performance(
#     "Priya",
#     85,
#     90,
#     95,
#     department="CSE",
#     year=3
# ))


# def process_payroll(name, base_salary, *bonuses, **details):
#     total_bonus = sum(bonuses)
#     gross_salary = base_salary + total_bonus
#     if gross_salary >= 80000:
#         tax = gross_salary * 0.2
#     elif gross_salary >= 50000:
#         tax = gross_salary * 0.1
#     else:
#         tax = gross_salary * 0.05
#     net_salary = gross_salary - tax 
#     result = {
#         "name": name, 
#         "base_salary": base_salary, 
#         "total_bonus": total_bonus, 
#         "gross_salary": gross_salary, 
#         "tax": tax, 
#         "net_salary": net_salary
#     }
#     result.update(details)
#     return result
# print({
#     'name': 'Sreeram',
#     'base_salary': 60000,
#     'total_bonus': 10000,
#     'gross_salary': 70000,
#     'tax': 7000.0,
#     'net_salary': 63000.0,
#     'department': 'IT',
#     'location': 'Hyderabad'
# })

# employees = [
#     {"name": "Sreeram", "salary": 60000, "rating": 4.8},
#     {"name": "Rahul", "salary": 40000, "rating": 3.5},
#     {"name": "Priya", "salary": 55000, "rating": 4.2},
#     {"name": "Anjali", "salary": 50000, "rating": 4.6},
#     {"name": "Mahesh", "salary": 45000, "rating": 3.8}
# ]

# def calculate_bonus(*employees):
#     result = []
#     bonus = 0
#     total_bonus = 0
#     for emp in employees:
#         if emp["rating"] >= 4.5:
#             bonus = emp["salary"] * 0.2
#             total_bonus += bonus
#         elif emp["rating"] >= 4.0:
#             bonus = emp["salary"] * 0.1
#             total_bonus += bonus
#         else:
#             bonus = emp["salary"] *0.05
#             total_bonus += bonus
#         final_salary = bonus + emp["salary"]
#         result.append({
#                 "name": emp["name"], 
#                 "bonus": bonus, 
#                 "final_salary": final_salary
#             })
#     print("Total Bonus: ", total_bonus)
#     return result

# print(calculate_bonus(*employees))



# balance = 15000
# withdrawal_amount = 4000
# if withdrawal_amount > balance:
#     print("Insufficient Balance")
# elif withdrawal_amount <= 0:
#     print("Invalid Withdrawal Amount")
# elif withdrawal_amount % 100 != 0:
#     print("Enter Amount in Multiples of 100")
# else:
#     balance -= withdrawal_amount
#     print("Withdrawal Successful")
#     print("Remaining Balance: ", balance)


# employees = [
#     {"name": "Sreeram", "present_days": 25},
#     {"name": "Rahul", "present_days": 18},
#     {"name": "Priya", "present_days": 28},
#     {"name": "Anjali", "present_days": 22},
#     {"name": "Mahesh", "present_days": 15}
# ]

# bonus = 0
# result = []
# cnt = 0
# total_bonus = 0
# for emp in employees:
#     if emp["present_days"] >= 25:
#         bonus = 5000
#         cnt += 1
#     elif emp["present_days"] >= 20:
#         bonus = 3000
#         cnt += 1
#     elif emp["present_days"] >= 15:
#         bonus = 1000
#         cnt += 1
#     else:
#         bonus = 0
#     total_bonus += bonus
#     result.append({
#         "name": emp["name"],
#         "bonus": bonus
#     })
# print("Total Bonus: ", total_bonus)
# print("Employees Receiving Bonus: ", cnt)
# print(result)


# products = [
#     {"name": "Laptop", "stock": 5, "min_stock": 10, "price": 50000},
#     {"name": "Mouse", "stock": 25, "min_stock": 20, "price": 500},
#     {"name": "Keyboard", "stock": 8, "min_stock": 15, "price": 1500},
#     {"name": "Monitor", "stock": 12, "min_stock": 10, "price": 12000},
#     {"name": "Headphones", "stock": 3, "min_stock": 10, "price": 2000}
# ]

# result = []
# cnt = 0
# required_quantity = 0
# restocking_cost = 0
# total_cost = 0
# for prod in products:
#     if prod["stock"] < prod["min_stock"]:
#         required_quantity = prod["min_stock"] - prod["stock"]
#         restocking_cost = required_quantity * prod["price"]
#         cnt += 1
#     else:
#         print("Sufficient Stock")
#         continue
#     total_cost += restocking_cost

#     result.append({
#         "name": prod["name"], 
#         "required_quantity": required_quantity, 
#         "restocking_cost": restocking_cost, 
#         "status": "Restock Required"

#     })

# print("Total Restocking Cost: ", total_cost)
# print("Products Requiring Restock: ", cnt)
# print(result)

# transactions = [
#     {"id": 101, "amount": 2000, "status": "Success"},
#     {"id": 102, "amount": 5000, "status": "Failed"},
#     {"id": 103, "amount": 8000, "status": "Success"},
#     {"id": 104, "amount": 150000, "status": "Success"},
#     {"id": 105, "amount": 3000, "status": "Success"},
#     {"id": 106, "amount": 4000, "status": "Failed"}
# ]

# amount = 0
# cnt = 0
# result = []
# for trans in transactions:
#     if trans["status"] == "Failed":
#         continue 
#     elif trans["status"] == "Success" and trans["amount"] > 100000:
#         print("Suspicious Transaction Detected")
#         break 
#     else:
#         amount += trans["amount"]
#         cnt += 1
#         result.append(trans["id"])
# print("Total Processed amount: ", amount)
# print("Successful Transactions: ", cnt)
# print("Processed IDs: ", result)

# students = [
#     {"name": "Sreeram", "attendance": ["P", "P", "A", "P", "P"]},
#     {"name": "Rahul", "attendance": ["A", "P", "A", "P", "A"]},
#     {"name": "Priya", "attendance": ["P", "P", "P", "P", "P"]},
#     {"name": "Anjali", "attendance": ["P", "A", "P", "P", "A"]}
# ]
# result = []
# cnt = 0
# for stud in students:
#     present_days = 0
#     absent_days = 0
#     for attend in stud["attendance"]:
#         if attend == "P":
#             present_days += 1
#         else:
#             absent_days += 1 
#     percentage = (present_days / len(stud["attendance"])) * 100
#     if percentage >= 75: 
#         status = "Eligible"
#         cnt += 1
#     else:
#         status = "Not Eligible"
#     result.append({
#         "name": stud["name"], 
#         "present": present_days, 
#         "absent": absent_days, 
#         "percentage": percentage,
#         "status": status
#     })
# print(result)
# print("Total Eligible Students: ", cnt)


# salary_hike = lambda salary: (
#     salary * 1.15 if salary >= 50000
#     else salary * 1.1
# )
# print(salary_hike(60000))
# print(salary_hike(40000))
# print(salary_hike(50000))

# salaries = [30000, 45000, 50000, 65000, 80000]
# updated_salary = list(
#     map(lambda salary: 
#         salary * 1.15 if salary >= 50000
#         else salary * 1.1, salaries)
# )
# print(updated_salary)

# employees = [
#     {"name": "Sreeram", "experience": 5, "rating": 4.8},
#     {"name": "Rahul", "experience": 2, "rating": 4.5},
#     {"name": "Priya", "experience": 6, "rating": 4.2},
#     {"name": "Anjali", "experience": 4, "rating": 4.7},
#     {"name": "Mahesh", "experience": 7, "rating": 3.8}
# ]

# eligible = list(
#     filter(lambda check: 
#            check["experience"] >= 4 and check["rating"] >= 4.5, employees)
# )
# print(eligible)

# products = [
#     {"name": "Laptop", "price": 55000, "rating": 4.5},
#     {"name": "Mouse", "price": 800, "rating": 4.2},
#     {"name": "Keyboard", "price": 1500, "rating": 4.7},
#     {"name": "Monitor", "price": 12000, "rating": 4.3},
#     {"name": "Headphones", "price": 2500, "rating": 4.8}
# ]

# result = sorted(
#     products,
#     key = lambda prod: prod["price"],
#     reverse=True
# )
# top_prod = [prod["name"] for prod in result[:3]]
# print(top_prod)

# employees = [
#     {"name": "A", "salary": 30000},
#     {"name": "B", "salary": 60000},
#     {"name": "C", "salary": 45000},
#     {"name": "D", "salary": 80000}
# ]
# eligible = list(filter(
#     lambda sal: sal["salary"] >= 40000, employees
# ))
# result = sorted(eligible,
#                 key = lambda sala: sala["salary"],
#                 reverse = True)
# print(result)

# units = [80, 150, 250, 100, 200]
# result = list(map(
#     lambda bill: (bill * 5 if bill <= 100
#     else bill * 7 if bill <= 200
#     else bill * 10
# ), units))
# print(result)

# products = [
#     {"name": "Laptop", "price": 60000},
#     {"name": "Mouse", "price": 800},
#     {"name": "Keyboard", "price": 2500},
#     {"name": "Monitor", "price": 15000}
# ]

# result = list(map(
#     lambda amc: {
#         "name": amc["name"],
#         "final_price": (
#         amc["price"] - amc["price"] * 0.2 if amc["price"] >= 10000
#         else amc["price"] - amc["price"] * 0.1 if amc["price"] >= 2000
#         else amc["price"]
#     )}, products
# ))
# print(result)

# students = [
#     {"name": "Sreeram", "marks": 92, "income": 300000},
#     {"name": "Rahul", "marks": 85, "income": 600000},
#     {"name": "Priya", "marks": 95, "income": 250000},
#     {"name": "Anjali", "marks": 78, "income": 200000},
#     {"name": "Mahesh", "marks": 90, "income": 450000}
# ]
# result = list(filter(
#     lambda stu: 
#     stu["marks"] >= 90 and stu["income"] <= 400000, students
# ))
# names = [stud["name"] for stud in result]
# print(names)

# employees = [
#     {"name": "Sreeram", "rating": 4.8, "experience": 5},
#     {"name": "Rahul", "rating": 4.5, "experience": 3},
#     {"name": "Priya", "rating": 4.8, "experience": 7},
#     {"name": "Anjali", "rating": 4.9, "experience": 4},
#     {"name": "Mahesh", "rating": 4.5, "experience": 6}
# ]
# result = sorted(
#     employees, 
#     key=lambda emp: (emp["rating"], emp["experience"]),
#     reverse=True
# )
# names = [emp["name"] for emp in result]
# print(names)

# students = [
#     {"name": "A", "marks": 90, "age": 20},
#     {"name": "B", "marks": 95, "age": 22},
#     {"name": "C", "marks": 90, "age": 19},
#     {"name": "D", "marks": 95, "age": 21}
# ]
# result = sorted(
#     students,
#     key=lambda mark: (-mark["marks"], mark["age"]),
#     reverse=False
# )
# names = [mark["name"] for mark in result]
# print(names)

# import copy
# salaries = [30000, 40000, 50000, 60000]
# copy_salary = copy.copy(salaries)
# copy_salary.append(70000)
# copy_salary[0] *= 1.2
# copy_salary[2] *= 1.1
# print("Original Salaries: ", salaries)
# print("Updated Salaries: ", copy_salary)

# import copy
# cart = [
#     ["Laptop", 50000], ["Mouse", 1000], ["Keyboard", 2000]
# ]
# copy_cart = copy.copy(cart)
# copy_cart[0][1] = 45000
# copy_cart.append(["Monitor", 12000])
# print("Original Cart: ", cart)
# print("Promotional Cart: ", copy_cart)

# import copy
# students = {
#     "class": "CSE",
#     "records": [
#         {"name": "Sreeram", "marks": [80, 85, 90]},
#         {"name": "Rahul", "marks": [70, 75, 80]}
#     ]
# }
# copy_students = copy.deepcopy(students)
# copy_students["class"] = "ECE"
# copy_students["records"][0]["marks"][0] = 95
# copy_students["records"][1]["marks"].append(90)
# print("Original Students: ", students)
# print("Updated Students: ", copy_students)

# import copy
# department = {
#     "name": "IT",
#     "employees": [
#         {"name": "Sreeram", "salary": 50000},
#         {"name": "Rahul", "salary": 40000}
#     ]
# }
# shallow_copy = copy.copy(department)
# deep_copy = copy.deepcopy(department)
# shallow_copy["name"] = "HR"
# shallow_copy["employees"][0]["salary"] = 60000
# deep_copy["name"] = "Finance"
# deep_copy["employees"][1]["salary"] = 50000
# print("Original Department:", department)
# print("Shallow Copy: ", shallow_copy)
# print("Deep Copy: ", deep_copy)

# import copy
# inventory = {
#     "warehouse": "Hyderabad",
#     "products": [
#         {"name": "Laptop", "stock": 10, "price": 50000},
#         {"name": "Mouse", "stock": 50, "price": 1000},
#         {"name": "Keyboard", "stock": 20, "price": 2000}
#     ]
# }
# copy_inventory = copy.deepcopy(inventory)
# copy_inventory["warehouse"] = "Banglore"
# copy_inventory["products"][0]["stock"] += 5
# copy_inventory["products"][1]["stock"] -= 10
# copy_inventory["products"].append({"name": "Monitor", "stock": 15, "price": 12000})
# total = 0
# for i in copy_inventory["products"]:
#     total += i["stock"] * i["price"]
# print("Original Inventory: ", inventory)
# print("Backup Inventory: ", copy_inventory)
# print("Total Inventory Value: ", total)

def most_repeated(s):
    freq = {}
    for i in s:
        if i in freq:
            freq[i] += 1
        else:
            freq[i] = 1 
    most_ch = ""
    cnt = 0
    for ch, coun in freq.items():
        if coun > cnt:
            cnt = coun 
            most_ch = ch 
    return most_ch, cnt 
s = "sreeram is an intern"
cha, most_count = most_repeated(s)
print("Most repeated character: ", cha)
print("Most count: ", most_count)
