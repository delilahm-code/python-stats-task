import numpy as np


# Functions to calculate the results
def calculate_mean(numbers):
    return np.mean(numbers)


def calculate_median(numbers):
    return np.median(numbers)


def calculate_std(numbers):
    return np.std(numbers)


# Empty list to store the 5 numbers
numbers = []

# Keep asking until there are 5 numbers
while len(numbers) < 5:
    number = input("Enter an integer: ")

    # Error handling: reject anything that is not a whole number
    if not number.isdigit():
        print("Error: enter a whole number")
    else:
        numbers.append(int(number))

# Print the results, rounded to 2 decimal places
print("Mean:", round(calculate_mean(numbers), 2))
print("Median:", round(calculate_median(numbers), 2))
print("Standard Deviation:", round(calculate_std(numbers), 2))