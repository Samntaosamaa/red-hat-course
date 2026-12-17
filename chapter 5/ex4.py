import sys

numbers = sys.argv[1:]

numbers = [float(num) for num in numbers]

total = sum(numbers)

average = total / len(numbers)

print("Sum =", total)
print("Average =", average)