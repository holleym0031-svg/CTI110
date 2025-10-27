"""
P3LAB_LastnameFirstname
Program: Make change with the fewest coins/bills.

- Reads a monetary amount (float) with two decimals.
- Converts to integer cents to avoid floating-point issues.
- Uses floor division (//) and subtraction to compute:
  dollars, quarters, dimes, nickels, pennies.
- Prints only denominations that are needed.
- Uses singular/plural denomination names correctly.
"""

# Read amount from stdin (no prompt for autograder compatibility)
amount = float(input().strip())

# Work in cents to avoid float precision problems
cents = round(amount * 100)

denoms = [
    ("dollar", 100),
    ("quarter", 25),
    ("dime", 10),
    ("nickel", 5),
    ("penny", 1),
]

outputs = []
for name, value in denoms:
    count = cents // value
    if count:
        # pluralize by adding 's' when count != 1 (penny -> pennies special case)
        if name == "penny":
            label = "penny" if count == 1 else "pennies"
        else:
            label = name if count == 1 else name + "s"
        outputs.append(f"{count} {label}")
        cents -= count * value  # subtraction as required

# If nothing to output, say 'no change'
if outputs:
    print("\n".join(outputs))
else:
    print("no change")
