"""Calculate the total and average of a list of marks."""

marks = [45, 78, 62, 90, 33]

total = sum(marks)
average = total / len(marks)  # len() gives the number of subjects

print(f"Total: {total}")
print(f"Average: {average:.2f}")  # .2f shows 2 digits after the decimal
