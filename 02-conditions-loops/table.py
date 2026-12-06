"""Print the multiplication table (1 to 10) of a number."""

number = int(input("Enter a number: "))

# range(1, 11) stops at 10, because the end value is not included
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
