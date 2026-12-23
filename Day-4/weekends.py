a = list(range(1, 31))
weekends = a[5::7] + a[6::7]
weekends.sort()
print(weekends)


question = input("Enter your question: ")
answer = input("Enter answer: ")
if (answer == "complete"):
    print("Move to next topic")
elif (answer == "partial"):
    print("Give a quick hint")
elif (answer == "not convincing"):
    print("Pass question to Harshitha and Dhanesh")
else:
    print("Tell Alekhya that team needs to practice")

user = {"name": "Alice", "role": "Intern", "skills": ["Python"]}
 
# 1. Safe lookup — NEVER crash on missing keys
print(user.get("city", "Not Provided"))   # "Not Provided" (no KeyError!)
 
# 2. Iterating cleanly
for key, value in user.items():
    print(f"{key} -> {value}")
 
# 3. Merging dicts (Python 3.9+)
defaults = {"active": True, "role": "Trainee"}
profile = defaults | user   # Right side ('user') wins on duplicate keys!