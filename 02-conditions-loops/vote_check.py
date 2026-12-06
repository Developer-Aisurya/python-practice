"""Check whether a person is old enough to vote in India (18+)."""

VOTING_AGE = 18  # minimum legal age to vote

age = int(input("Enter your age: "))

if age >= VOTING_AGE:
    print("You can vote.")
else:
    print("You cannot vote yet.")
