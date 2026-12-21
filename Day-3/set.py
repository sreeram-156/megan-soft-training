# Creating a set

numbers = {10, 20, 30, 20, 40, 10}
print(numbers)
print("Number of unique elements: ", len(numbers))

# Adding elements

skills = {"Python", "SQL"}
skills.add("Java")
skills.update(["HTML", "CSS", "JavaScript"])
print(skills)

# Removing elements
fruits = {"Apple", "Banana", "Mango", "Orange"}
fruits.remove("Banana")
fruits.discard("Grapes")
fruits.pop()
print(fruits)

# Set Operations
python_students = {"Ram", "Sita", "John"}
sql_students = {"Sita", "John", "David"}
print("Union: ", python_students | sql_students)
print("Intersection: ", python_students & sql_students)
print("Difference: ", python_students - sql_students)

# Duplicate Removal
registered_emails = [
    "a@gmail.com", 
    "b@gmail.com",
    "a@gmail.com",
    "c@gmail.com",
    "b@gmail.com"
]

unique_emails = set(registered_emails)
print("Original count: ", len(registered_emails))
print("Unique count: ", len(unique_emails))
print("Unique emails: ", unique_emails)