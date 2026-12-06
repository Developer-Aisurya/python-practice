"""Tell whether a number is even or odd."""

number = int(input("Enter a number: "))

# An even number leaves no remainder when divided by 2
if number % 2 == 0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")
