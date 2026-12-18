total = 0

while True:
    try:
        number = int(input("Enter an integer: "))
        total += number

    except ValueError:
        print("Invalid input, try again")

    except KeyboardInterrupt:
        print("\nProgram interrupted")

        break

    except EOFError:
        print("\nEnd of input")

        break

print("Total =", total)