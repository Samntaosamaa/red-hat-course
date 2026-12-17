def get_positive():
    num = int(input("Enter a positive number: "))

    if num > 0:
        return num
    else:
        return 0


result = get_positive()

if result == 0:
    print("Invalid number")
else:
    print("Number:", result)