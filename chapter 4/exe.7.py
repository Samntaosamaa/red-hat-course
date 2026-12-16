def positive(*args, num=0):
    count = 0

    for value in args:
        if value > num:
            count += 1

    return count


result = positive(5, -10, 10, -20, 30, num=0)

print(result)