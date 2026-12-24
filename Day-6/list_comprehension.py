# nums = [1, 2, 3, 4, 5, 6]
# # --- Traditional Loop (4 lines) ---
# evens_sq = []
# for n in nums:
#     if n % 2 == 0:
#         evens_sq.append(n * n)


# # Syntax: [WHAT_TO_KEEP for ITEM in COLLECTION if CONDITION]


# # --- List Comprehension (1 line) ---
# evens_sq = [n * n for n in nums if n % 2 == 0]
# print(evens_sq)   # [4, 16, 36]
# # --- Dict Comprehension ---
# square_map = {n: n * n for n in nums if n % 2 == 0}
# print(square_map) # {2: 4, 4: 16, 6: 36}
# # --- Set Comprehension (auto-deduplicates!) ---
# words = ["Python", "SQL", "python", "GenAI", "sql"]
# unique_lower = {w for w in words}
# print(unique_lower) # {'python', 'sql', 'genai'}


# n = 2
# table = [f"{n} * {i} = {n * i}" for i in range(1, 11)]
# print(table)

# scores = [92, 74, 58, 35]
# grades = []
# for s in scores:
#     if s >= 90:
#         grades.append("A")
#     elif s >= 70:
#         grades.append("B")
#     elif s >= 50:
#         grades.append("C")
#     else:
#         grades.append("Fail")

# grades = ["A" if s >= 90 else "B" if s >= 70 else "C" if s >= 50 else "Fail" for s in scores]
# print(grades)


# matrix = [[1, 2, 3], [4, 5, 6]]
 
# flat = []
# for row in matrix:          # 1. Outer loop
#     for num in row:         # 2. Inner loop
#         flat.append(num)    # 3. Result
 
# print(flat)  # [1, 2, 3, 4, 5, 6]

# flat = [num for row in matrix for num in row]
# print(flat)



# # 1. IT Service Desk: Filter Open Tickets

# tickets = [
#     {"id": 101, "status": "Open"}, 
#     {"id": 102, "status": "Closed"}, 
#     {"id": 103, "status": "Open"}, 
#     {"id": 104, "status": "Pending"}, 
#     {"id": 105, "status": "Open"}
# ]

# open_tickets = [
#     ticket["id"]
#     for ticket in tickets
#     if ticket["status"] == "Open"
# ]

# print(open_tickets)

# # 2. Training Room: Identify Students Who Failed

# students = {
#     "Sreeram": 85,
#     "Mahesh": 42, 
#     "Surya": 95, 
#     "Srinivas": 35
# }

# failed_students = [
#     name 
#     for name, marks in students.items()
#     if marks < 50
# ]

# print(failed_students)

# # 3. Shopping Application: Apply Discounts

# prices = [500, 1500, 800, 2000, 3000]

# discounted_price = [
#     price * 0.8 if price > 1000 else price 
#     for price in prices
# ]

# print(discounted_price)


# # 4. Employee Management: Generate Email Address

# employees = ["Sreeram", "Mahesh", "Surya"]

# emails = [
#     name.lower() + "@megansoft.com"
#     for name in employees
# ]

# print(emails)


# salaries = [25000, 45000, 60000, 30000, 75000]

# high_salary = [
#     salary 
#     for salary in salaries
#     if salary > 40000
# ]
# print(high_salary)

# tickets = ["Open", "Closed", "Open", "Pending", "Closed"]
# unique_tickets = {
#     ticket 
#     for ticket in tickets
# }
# print(unique_tickets)

# students = {
#     "Alice": 95, 
#     "Bob": 45, 
#     "Charlie": 75, 
#     "David": 30
# }

# pass_students = {
#     name 
#     for name, marks in students.items()
#     if marks >= 50
# }
# print(pass_students)

# employees = [
#     {"name": "Alice", "salary": 40000, "department": "IT"}, 
#     {"name": "Bob", "salary": 55000, "department": "HR"}, 
#     {"name": "Charlie", "salary": 65000, "department": "IT"}, 
#     {"name": "David", "salary": 30000, "department": "Finance"}
# ]

# # Employee name
# emp_name = [
#     emp["name"]
#     for emp in employees
#     if emp["department"] == "IT"
# ]
# print(emp_name)

# # Unique Departments
# dept_name = {
#     dept["department"] 
#     for dept in employees
# }
# print(dept_name)

# # Salaries
# salaries = [
#     emp["name"] 
#     for emp in employees 
#     if emp["salary"] > 50000 
# ]
# print(salaries)

# # Salary Increment
# increment = {
#     emp["name"]: emp["salary"] * 0.1
#     for emp in employees
#     if emp["department"] == "IT"
# }
# print(increment)


# salary_dict = {
#     emp["name"]: (
#         emp["salary"] * 1.15 if emp["department"] == "IT"
#     else emp["salary"] * 0.1 if emp["department"] == "HR"
#     else emp["salary"] * 0.05 if emp["department"] == "Finance" 
#     else emp["salary"]
#     )
#     for emp in employees
# }
# print(salary_dict)


