# 1. Employee Database Backup 
import copy 
employees = {
    "department": "IT", 
    "records": [
        {"name": "Sreeram", "salary": 30000},
        {"name": "Mahesh", "salary": 40000}
    ]
}
backup = copy.deepcopy(employees)
backup["records"][0]["salary"] = 50000
print("Original: ", employees)
print("Backup: ", backup)


# 2. Banking Account Management
import copy 
accounts = {
    "branch": "Hyderabad", 
    "customers": [
        {"name": "Sreeram", "balance": 50000}, 
        {"name": "Mahesh", "balance": 30000}
    ]
}
accounts_copy = copy.deepcopy(accounts)
accounts_copy["customers"][0]["balance"] -= 10000
print("Original Accounts: ", accounts)
print("Modified Accounts: ", accounts_copy)



# 3. E-Commerce Product Inventory
import copy 
inventory = {
    "electonics": [
        {"product": "Laptop", "price": 50000}, 
        {"product": "Mouse", "price": 1000}
    ]
}
sale_inventory = copy.deepcopy(inventory)
sale_inventory["electonics"][0]["price"] = 45000
print("Original Inventory: ", inventory)
print("Sale Inventory: ", sale_inventory)


# 4. Student Examination Results
import copy 
results = {
    "student": "Sreeram", 
    "subjects": {
        "Python": 85, 
        "SQL": 90, 
        "Power BI": 80
    }
}
revised_results = copy.deepcopy(results)
revised_results["subjects"]["Python"] = 95
print("Original Results: ", results)
print("Revised Results: ", revised_results)


# 5. Travel Booking Management
import copy 
booking = {
    "customer": "Sreeram", 
    "destination": "Goa", 
    "hotels": ["Hotel A", "Hotel B"], 
    "activities": ["Beach", "Water Sports"]
}
new_booking = copy.deepcopy(booking)
new_booking["destination"] = "Kerala"
new_booking["hotels"].append("Hotel C")
new_booking["activities"].remove("Water Sports")
print("Original Booking: ", booking)
print("Modified Booking: ", new_booking)