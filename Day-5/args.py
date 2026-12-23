def calculate_bill(*prices):
    total = 0
    for price in prices:
        total += price
    print("Total Bill: ", total)
    print("Number of products: ", len(prices))
calculate_bill(50, 40, 60, 70, 100)

def salary_details(*salaries):
    print("Highest Salary: ", max(salaries))
    print("Lowest Salary: ", min(salaries))
    print("Average Salary: ", sum(salaries)/ len(salaries))
salary_details(25000, 10000, 50000, 45000, 65000)

def display_details(*data):
    for item in data:
        print("Value: ", item)
        print("Data Type: ", type(item))
display_details(101, "Sreeram", 85.5, True)