# Local Scope - Variable declared inside a function.
def student():
    name = "Sreeram"
    age = 22
    print(name)
    print(age)
student()

def employee():
    salary = 50000
    print(salary)
employee()
# print(salary)

# Enclosing Scope - Variable declared inside an outer function and can be accessed by an inner function belongs to the enclosing scope of the inner function
def college():
    college_name = "SVCE"

    def student():
        print(college_name)
    student()
college()

def student_management():
    dept = "Computer Science"
    def display_student():
        student_name = "Sreeram"
        print("Student: ", student_name)
        print("Department: ", dept)
    display_student()
student_management()

# Global Scope - Variable declared outside all functions
company = "Microsoft"

def employee():
    print(company)
employee()
print(company)

count = 10
def update():
    global count
    count = 20
    print(count)
update()
print(count)

# Built-In Scope - Contains pre-defined names provided by Python

numbers = [10, 20, 30, 40, 50, 60]
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))

# LEGB Example

company = "Google"  # Global

def outer_function():
    department = "Engineering" # Enclosing
    def inner_function():
        employee = "Sreeram" # Local
        print("Employee: ", employee)
        print("Department: ", department)
        print("Company: ", company)
        print("Number: ", len(employee))
    inner_function()
outer_function()


hospital_name = "CR Reddy Hospital"
def patient_details():
    patient_name = "Krishna"
    print("Hospital: ", hospital_name)
    print("Patient: ", patient_name)
patient_details()

def employee_department():
    department = "IT"
    def employee_details():
        print("Department: ", department)
    employee_details()
employee_department()

balance = 5000
def deposit():
    global balance 
    balance += 2000
    print(balance)
deposit()
print(balance)

store_name = "SVC Stores"
def shopping_cart():
    discount = 10
    def bill():
        total_amount = 2000
        print("Store Name: ", store_name)
        print("Discount: ", discount)
        print("Total Amount: ", total_amount)
    bill()
shopping_cart()

