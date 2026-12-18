numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

while True:
    user_input = input("Enter an index or end: ")

    if user_input == "end":
        break

    try:
        index = int(user_input)

        if index < 0:
            raise IndexError

        print(numbers[index])

    except ValueError:
        print("Please enter a number")

    except IndexError:
        print("Index out of range")