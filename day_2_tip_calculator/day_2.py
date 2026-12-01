#Day 2 - Tip Calculator
bill = float(input("Welcome to the tip calculator!\nWhat was the total bill? £"))
tip = float(input("What is the tip you would like to give? 10, 12, 20 or custom: "))
people = int(input("How many people would you like to split the bill? "))

# Logic
get_percent = tip/100
relative_tip = bill * get_percent
# print(relative_tip)
get_bill_with_tip = bill + relative_tip
# print(get_bill_with_tip)
final_bill = get_bill_with_tip / people
# print(final_bill)
final_bill = round(float(final_bill),2)

print(f"Each person should pay: £{final_bill}")