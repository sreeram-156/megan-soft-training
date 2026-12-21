# Creating and accessing a tuple
employee = ("Sreeram", 101, "Python Developer", 25000)
print(employee)
print(employee[0])
print(employee[-1])

# Tuple Slicing
numbers = (10, 20, 30, 40, 50, 60)
print(numbers[1:4])
print(numbers[:5])
print(numbers[3:])
print(numbers[::-1])

# Tuple Methods
numbers = (10, 20, 30, 20, 30)
print(numbers.index(30))
print(numbers.count(20))

# Tuple Unpacking
student = ("Sreeram", 21, "CSE")
name, age, dept = student
print("Name: ", name)
print("Age: ", age)
print("Department: ", dept)

# GPS Co-Ordinates

location = [17.3850, 79.3967]
latitude = location[0]
longitude = location[1]
print("Latitude: ", latitude)
print("Longitude: ", longitude)