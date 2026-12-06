"""Electricity bill calculator based on slab rates.

Slabs (example rates, real rates may differ):
    First 100 units   -> Rs. 3 per unit
    101 to 200 units  -> Rs. 4 per unit
    Above 200 units   -> Rs. 5 per unit
"""

SLAB_1_LIMIT = 100
SLAB_2_LIMIT = 200
RATE_1 = 3
RATE_2 = 4
RATE_3 = 5


def calculate_bill(units):
    """Return the total bill amount for the given units."""
    if units <= SLAB_1_LIMIT:
        return units * RATE_1
    elif units <= SLAB_2_LIMIT:
        # Full first slab + remaining units at the second rate
        return SLAB_1_LIMIT * RATE_1 + (units - SLAB_1_LIMIT) * RATE_2
    else:
        # Full first and second slabs + remaining units at the third rate
        return (
            SLAB_1_LIMIT * RATE_1
            + (SLAB_2_LIMIT - SLAB_1_LIMIT) * RATE_2
            + (units - SLAB_2_LIMIT) * RATE_3
        )


# Keep asking until the user gives a valid, non-negative number
while True:
    try:
        units = int(input("Enter units: "))
        if units < 0:
            print("Units cannot be negative.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a number.")

print(f"Your bill is Rs. {calculate_bill(units)}")
