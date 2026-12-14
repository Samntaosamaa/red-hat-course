numbers = []

while True:
    num = input("enter number: ")

    if num == "end":
        break
    else:
        numbers.append(int(num))

print(numbers)

sum = 0

for i in numbers:
    sum += i

print(sum)