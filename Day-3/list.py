# Creating and accessing a list
name = ["Ram", "Sita", "John", "David"]
print(name)
print(name[0])
print(name[-1])

# Adding Elements
shopping_cart = ["Mouse", "Laptop"]
shopping_cart.append("Keyboard")
shopping_cart.insert(1, "Monitor")
shopping_cart.extend(["USB", "Headphones"])
print(shopping_cart)

# Removing Elements
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]
fruits.remove("Banana")
fruits.pop()
del fruits[0]
print(fruits)

# Updating and Sorting elements

marks = [84, 45, 70, 61, 54]
marks[1] = 90

marks.sort()
print("Ascending: ", marks)

marks.sort(reverse = True)
print("Descending: ", marks)

# Shopping Cart

cart = []

cart.append("Mouse")
cart.append("Keyboard")
cart.append("Laptop")
print("Cart: ", cart)

cart.remove("Mouse")
print("Updated Cart: ", cart)

print("Length: ", len(cart))
