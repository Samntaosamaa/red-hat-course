text = input("enter digit: ")

if text.isdigit():
    count = 0
    for digit in text:
        count += 1
    print(count)
else:
    print("the input is not int")
    