# 1. Employee Management: Calculate Salary Increments
employees = {
    "Sreeram": 45000, 
    "Mahesh": 60000, 
    "Surya": 50000
}

updated_salaries = {
    name: salary * 1.10
    for name, salary in employees.items()
}

print(updated_salaries)

# 2. Training Management: Assign Grades to Students

students = {
    "Sreeram": 92,
    "Mahesh": 74, 
    "Surya": 58, 
    "Srinivas": 35
}

grades = {
    name : (
        "A" if marks >= 90
        else "B" if marks >= 70
        else "C" if marks >= 50
        else "Fail"
    )
    for name, marks in students.items()
}

print(grades)


# 3. Banking: Identify High Balance Accounts

accounts = {
    "Sreeram": 50000,
    "Mahesh": 150000,
    "Surya": 75000, 
    "Srinivas": 200000
}

high_balance_accounts = {
    name: balance 
    for name, balance in accounts.items()
    if balance > 100000
}

print(high_balance_accounts)