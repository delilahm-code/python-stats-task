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
    # Error handling: try to turn the input into an integer
    try:
        number = int(input("Enter an integer: "))
        numbers.append(number)
    # If it is not a whole number, show an error and ask again
    except ValueError:
        print("Error: enter a whole number")

# Print the results, rounded to 2 decimal places
print("Entered numbers:",numbers)
print("Mean:", round(calculate_mean(numbers), 2))
print("Median:", round(calculate_median(numbers), 2))
print("Standard Deviation:", round(calculate_std(numbers), 2))
