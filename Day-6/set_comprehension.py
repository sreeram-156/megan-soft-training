# 1. IT Department: Find Unique Software Applications

software = [
    "Python", 
    "Excel", 
    "Teams",
    "Python", 
    "Outlook",
    "Excel", 
    "Teams"
]

unique_software = {app for app in software}

print(sorted(unique_software))


# 2. Employee Database: Find Unique Departments

employees = [
    {"name": "Alice", "department": "IT"}, 
    {"name": "Bob", "department": "HR"}, 
    {"name": "Charlie", "department": "IT"}, 
    {"name": "David", "department": "Finance"}, 
    {"name": "Emma", "department": "HR"}
]

departments = {
    emp["department"]
    for emp in employees
}

print(sorted(departments))


# 3. Website Application: Find Unique Visitors

visitors = [101, 102, 103, 101, 104, 102, 105]

unique_visitors = {
    user for user in visitors
}

print(sorted(unique_visitors))


