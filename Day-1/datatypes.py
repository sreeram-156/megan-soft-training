# Integer
a = 10
print("Integer: ", a)
print(type(a))
# Immutable: Integer cannot be modified once created.

# Float
b = 25.5
print("\nFloat: ", b)
print(type(b))
# Immutable: Float elements cannot be modified once created.

# Complex
c = 5 + 9j
print("\nComplex: ", c)
print(type(c))
print(c.real)
print(c.imag)
# Immutable: Complex elements cannot be modified after created.

# String
d = "Python"
print("\nString: ", d)
print(type(d))
# Immutable: String elements cannot be modified. Individual elements cannot be modified.

# Boolean
e = True
print("\nBoolean: ", e)
print(type(e))
# Immutable: Boolean elements cannot be modified.

# List
f = ["Sreeram", 21, True, 91.5]
print("\nList: ", f)
print(type(f))
# Mutable: List elements can be added, removed and modified.

# Tuple
g = (10, 45.7, False, 20)
print("\nTuple: ", g)
print(type(g))
# Immutable: Elements can be modified after created.

# Set
h = {10, 20, 30, 40}
print("\nSet: ", h)
print(type(h))
# Mutable: Elements can be added and removed.

# Frozen Set
i = ({10, 20, 30, 40, 50})
print("\nFrozen Set: ", i)
print(type(i))
# Immutable: Elements can't be added and removed.

# Dictionary
j = {"name": "Sreeram", "age": 21}
print("\nDictionary: ", j)
print(type(j))
# Mutable: Key-Value pairs can be added, modified and removed after creation.

# Range
k = range(1, 11)
print("\nRange: ", k)
print(type(k))
# Immutable: Sequence cannot be modified after initialized.

# None
l = None
print("\nNone: ", l)
print(type(l))
# Immutable: None is a singleton element represents the absence of a value.
