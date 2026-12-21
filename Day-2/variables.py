# Rule 1: A variable name must start with a letter or underscore

# Valid
name = "Sreeram"
_age = 22
age = 25
print(name)
print(_age)
print(age)

# Invalid
# 1name = "Sreeram"

# Rule 2: A variable name cannot start with a number
age1 = 22
# 1age = 25
print(age1)

# Rule 3: A variables can contain letters, numbers and underscores.
student_name = "Sreeram"
student1 = "Ram"
total_marks = 95

print(student_name)
print(student1)
print(total_marks)

# Invalid
# student-name = "Sreeram"
# student@name = "Ram"
# total marks = 87

# Rule 4: Spaces are not allowed.
first_name = "Sreeram"
firstname = "Ram"

print(first_name)
print(firstname)

# Invalid
# first name = "Sreeram"

# Rule 5: Python keywords cannot be used as variable names.

# if = 10
# class = 15
# for = 20

# Rule 6: Variable names are case-sensitive - Python treats uppercase and lowercase letters differently.
name = "Sreeram"
Name = "Ram"
NAME = "Harsha"

print(name)
print(Name)
print(NAME)

# Rule 7: Avoid using built-in functions as variable names.
sum = 10
max = 20
min = 30

print(sum)
print(max)
print(min)