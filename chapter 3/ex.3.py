numbers = set()
count = 0

while True:
    num = input("enter number: ")

    if num == "end":
        break

    elif num in numbers:
        count += 1

    else:
        numbers.add(int(num))

print(numbers)
print("duplicates =", count)
