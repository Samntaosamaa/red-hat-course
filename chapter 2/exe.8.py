num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))

sum = 0

if num1 > num2:
    num1, num2 = num2, num1

for i in range(num1, num2 + 1):
    sum += i

print(sum)