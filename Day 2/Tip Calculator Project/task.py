print("Welcome to the tip calculator!\n")
bill = float(input("What was the total bill?\n$"))
tip = int(input("What percentage tip would you like to give? 10 12 15\n"))
people = int(input("How many people to split the bill? \n"))
tip_percentage = tip / 100
tip_amount = bill * tip_percentage
total = bill + tip_amount
bill_per_person = round(total / people , 2)

print(f"Each person should pay {bill_per_person}")


