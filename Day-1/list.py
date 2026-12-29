# def register_skills(skill, user_skills = []):
#     user_skills.append(skill)
#     return user_skills

# print("Alice: ", register_skills("Python"))
# print("Bob: ", register_skills("GenAI"))

# def register_skills(skill, user_skills = []):
#     if user_skills is not None:
#        courses = []
#     courses.append(skill)
#     return user_skills

# print("Alice: ", register_skills("Python"))
# print("Bob: ", register_skills("GenAI"))

# def register_skills(skill):
#     user_skills = []
#     user_skills.append(skill)
#     return user_skills

# print("Alice: ", register_skills("Python"))
# print("Bob: ", register_skills("GenAI"))
# print("Charlie: ", register_skills("Java"))

# def register_skills(skill, user_skills = []):
#     user_skills.append(skill)
#     return user_skills

# print("Alice: ", register_skills("Python", []))
# print("Bob: ", register_skills("GenAI", []))
# print("Charlie: ", register_skills("Java", []) )

def register_skills(skill, user_skills = None):
    if user_skills is None:
        course = []
        course.append(skill)
    return course
print(register_skills("Python"))
print(register_skills("GenAI"))