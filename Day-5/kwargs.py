def employee_details(**kwargs):
    print(kwargs)
employee_details(
    name = "Sreeram",
    age = 22,
    department = "CSE",
    salary = 10000
)

def student_registration(**details):
    print("Student Registration Details")
    for key, value in details.items():
        print(key, ":", value)
student_registration(
    name = "Sreeram",
    roll_number = 156,
    department = "AIML",
    city = "Hyderabad"
)

print("-------------------------")

student_registration(
    name = "Mahesh",
    roll_number = 162,
    department = "ECE",
    city = "Tirupati",
    scholarship = True
)

def employee_details(**details):
    print("Employee Details: ")
    for key, value in details.items():
        print(key, ":", value)
    print("Total Details: ", len(details))
employee_details(
    name = "Sreeram",
    age = 22, 
    department = "IT", 
    salary = 50000, 
    city = "Hyderabad"
)

def patient_registration(**details):
    print("Patient Details: ")
    for key, value in details.items():
        print(key, ":", value)
patient_registration(
    name = "Krishna",
    age = 35, 
    disease = "Fever", 
    doctor = "Dr. Kumar"
)

patient_registration(
    name = "Rahul", 
    age = 45, 
    disease = "Diabetes",
    room = 205, 
    doctor = "Dr. Ramesh", 
    insurance = True
)

def order_details(**items):
    total = 0
    print("Order Details: ")
    for key, value in items.items():
        print(key, ":", value)
        total += value 
    print("Total Bill: ", total)
    print("Number of Products: ", len(items))
order_details(
    Laptop = 55000, 
    Mouse = 500, 
    Keyboard = 1200, 
    Monitor = 10000
)