import keyword
print("Python Reserved Keywords: ")
for word in keyword.kwlist:
    print(word)

print("\nKeyword Checking: ")
print("if: ", keyword.iskeyword("if"))
print("class: ", keyword.iskeyword("class"))
print("name: ", keyword.iskeyword("name"))