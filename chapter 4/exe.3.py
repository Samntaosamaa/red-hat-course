def my_sum(*args):
    total = 0

    for num in args:
        total += num

    return total


result = my_sum(10, 20, 30, 40)

print("Total =", result)