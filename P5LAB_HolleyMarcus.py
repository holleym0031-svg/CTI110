# Marcus Holley
# 11/30/2025
# P5LAB – Self-Checkout Change
# Simulate a self-checkout: generate a random amount owed, ask the user how
# much cash they put in, then calculate and disperse the change.

import random


def disperse_change(change_amount):
    """
    Takes a float (amount of change owed) and prints how many
    dollars, quarters, dimes, nickels, and pennies are needed.
    No value is returned.
    """
    # Convert to cents to avoid floating-point issues
    cents = int(round(change_amount * 100))

    dollars = cents // 100
    cents = cents % 100

    quarters = cents // 25
    cents = cents % 25

    dimes = cents // 10
    cents = cents % 10

    nickels = cents // 5
    cents = cents % 5

    pennies = cents

    # Print only denominations that are actually used
    if dollars > 0:
        print(f'{dollars} Dollars')
    if quarters > 0:
        print(f'{quarters} Quarters')
    if dimes > 0:
        print(f'{dimes} Dimes')
    if nickels > 0:
        print(f'{nickels} Nickels')
    if pennies > 0:
        print(f'{pennies} Pennies')


def main():
    # Random total owed (amount customer owes the store)
    amount_owed = round(random.uniform(0.01, 100.00), 2)

    print(f'You owe ${amount_owed:.2f}')

    # Get cash amount from the user
    cash = float(input('How much cash will you put in the self-checkout? '))

    # Calculate and display change
    change = round(cash - amount_owed, 2)
    print(f'Change is: ${change:.2f}')

    # Break down the change by denomination
    disperse_change(change)


# Call main so the program actually runs
if __name__ == '__main__':
    main()
