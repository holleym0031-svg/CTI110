# Marcus Holley
# Date: 2025-09-29
# Assignment Name: P1HW2 – Travel Expenses
# Description: Ask the user for a trip budget, destination, and three expenses;
#              then summarize expenses and show the remaining balance.
#
# ------------------------- PSEUDOCODE -------------------------
# 1) Display title line that explains the program
# 2) ASK user to enter travel budget -> store in budget
# 3) ASK user to enter travel destination -> store in dest
# 4) ASK user how much they will spend on gas -> store in gas
# 5) ASK user how much they will spend on accommodation/hotel -> store in hotel
# 6) ASK user how much they will spend on food -> store in food
# 7) CALCULATE total_expenses = gas + hotel + food
# 8) CALCULATE remaining = budget - total_expenses
# 9) DISPLAY formatted travel expense summary with all values and remaining balance
# -------------------------------------------------------------

print("This program calculates and displays travel expenses\n")

budget = float(input("Enter Budget: "))
dest = input("\nEnter your travel destination: ")

gas = float(input("\nHow much do you think you will spend on gas? "))
hotel = float(input("\nApproximately, how much will you need for accomodation/hotel? "))
food = float(input("\nLast, how much do you need for food? "))

total_expenses = gas + hotel + food
remaining = budget - total_expenses

print("\n------------Travel Expenses------------")
print(f"Location: {dest}")
print(f"Initial Budget: {budget:g}")
print(f"\nFuel: {gas:g}")
print(f"Accomodation: {hotel:g}")
print(f"Food: {food:g}")
print(f"\nRemaining Balance: {remaining:g}")
