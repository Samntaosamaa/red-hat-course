def sum_average(*args):
    total = 0

    for num in args:
        total += num

    if len(args) == 0:
        return (0, 0)

    average = total / len(args)

    return (total, average)


result = sum_average(10, 20, 30, 40)

print("Sum =", result[0])
print("Average =", result[1])