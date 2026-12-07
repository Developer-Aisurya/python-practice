"""Look up the price of a canteen item using a dictionary."""

prices = {"chai": 10, "samosa": 15, "jalebi": 20}

# .strip() removes extra spaces, .lower() makes "Chai" and "CHAI" work too
item = input("What do you want to eat? ").strip().lower()

if item in prices:
    print(f"{item.capitalize()}: Rs. {prices[item]}")
else:
    print("This item is not available.")
