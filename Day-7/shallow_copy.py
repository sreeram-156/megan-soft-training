# 1. Employee Salary Management
import copy 
employees = [
    {"name": "Sreeram", "salary": 30000},
    {"name": "Mahesh", "salary": 40000}
]
backup = copy.copy(employees)
backup[0]["salary"] = 35000
print("Original Employees: ", employees)
print("Backup Employees: ", backup)



# 2. Student Marks Management
import copy
students = {
    "class": "Python", 
    "marks": [80, 90, 70]
}
backup = copy.copy(students)
backup["marks"].append(100)
print("Original: ", students)
print("Backup: ", backup)



# 3. Shopping Cart Management
import copy 
cart = [
    ["Laptop", 50000], 
    ["Mouse", 1000]
]
new_cart = copy.copy(cart)
new_cart[0][1] = 45000
print("Original Cart: ", cart)
print("New Cart: ", new_cart)



# 4. Hospital Patient Records
import copy
patient = {
    "name": "Mahesh",
    "age": 30, 
    "medicines": ["Paracetamol", "Vitamin D"]
}
patient_copy = copy.copy(patient)
patient_copy["name"] = "Sreeram"
patient_copy["medicines"].append("Vitamin C")
print("Original Patient: ", patient)
print("Copied Patient: ", patient_copy)



# 5. IT Project Management
import copy
project = {
    "project_name": "Data Pipeline", 
    "team": ["Sreeram", "Mahesh"], 
    "budget": 500000
}
project_copy = copy.copy(project)
project_copy["budget"] = 600000
project_copy["team"].append("Surya")
print("Original Project: ", project)
print("Copied Project: ", project_copy)