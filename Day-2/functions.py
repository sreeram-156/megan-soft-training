# Integer
num1 = 10
num2 = -5
print("Absolute Value: ", abs(num2))
print("Minimum: ", min(num1, num2))
print("Maximum: ", max(num1, num2))
print("Power: ", pow(num1, 2))
print("Type: ", type(num2))

# Float
price = 98.57
value = 5.8
print("Rounding: ", round(price))
print("Integer: ", int(price))
print("Checking: ", value.is_integer())
print("Type: ", type(value))

# Complex
num = 4 + 6j
print("Complex Number: ", num)
print("Real Part: ", num.real)
print("Imaginary Part: ", num.imag)
print("Conjugate: ", num.conjugate())
print("Type: ", type(num))

# Strings
name = "python programming"
print("Upper: ", name.upper())
print("Lower: ", name.lower())
print("Title: ", name.title())
print("Capitalize: ", name.capitalize())
print("Length: ", len(name))
print("Replace: ", name.replace("python", "java"))
print("Split: ", name.split())
print("Startswith: ", name.startswith("python"))
print("Endswith: ", name.endswith("programming"))
print("Count: ", name.count("p"))

# List
numbers = [10, 20, 30, 40, 50]

numbers.append(60)
print("After append: ", numbers)

numbers.insert(1, 15)
print("After inserting: ", numbers)

numbers.remove(40)
print("After removing: ", numbers)

numbers.pop()
print("After pop: ", numbers)

numbers.sort()
print("After sorting: ", numbers)

numbers.reverse()
print("After reverse: ", numbers)

print("Length: ", len(numbers))
print("Minimum: ", min(numbers))
print("Maximum: ", max(numbers))
print("Sum: ", sum(numbers))
print("Count: ", numbers.count(50))
print("Index: ", numbers.index(30))

# Tuple

numbers = (10, 20, 30, 20, 30, 40)

print("Tuple: ", numbers)
print("Lenght: ", len(numbers))
print("Count: ", numbers.count(20))
print("Index: ", numbers.index(30))
print("Maximum: ", max(numbers))
print("Minimum: ", min(numbers))
print("Sum: ", sum(numbers))

# Set

set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

set1.add(70)
print("After add: ", set1)

set1.remove(20)
print("After remove: ", set1)

print("Union: ", set1.union(set2))
print("Intersection: ", set1.intersection(set2))
print("Difference: ", set1.difference(set2))
print("Symmetric Difference: ", set1.symmetric_difference(set2))
print("Length: ", len(set1))

# Frozen Set

set1 = frozenset({10, 20, 30})
set2 = frozenset({20, 30, 40})

print("Frozenset: ", set1)
print("Union: ", set1.union(set2))
print("Intersection: ", set1.intersection(set2))
print("Difference: ", set1.difference(set2))
print("Is subset: ", frozenset({10, 20}).issubset(set1))
print("Length: ", len(set1))

# Dictionary


student = {
    "name": "Sreeram",
    "age": 22,
    "course": "Python"
}

print("Dictionary:", student)

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
print("Name:", student.get("name"))

student.update({"age": 23})
print("After update:", student)

student.pop("course")
print("After pop:", student)

print("Length:", len(student))


# Boolean


a = 10
b = 20

result1 = a > b
result2 = a < b

print("Result 1:", result1)
print("Result 2:", result2)
print("AND:", result1 and result2)
print("OR:", result1 or result2)
print("NOT:", not result1)

print("Type:", type(result1))
print("Boolean to integer:", int(True))


# Range


numbers = range(1, 6)

print("Range:", list(numbers))
print("Start:", numbers.start)
print("Stop:", numbers.stop)
print("Step:", numbers.step)
print("Length:", len(numbers))

for num in numbers:
    print(num)


# None Type


value = None

print("Value:", value)
print("Type:", type(value))
print("Is None:", value is None)

value = 100

print("Updated value:", value)
