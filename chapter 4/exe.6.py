def positive_numbers(numbers):
    result = []

    for num in numbers:
        if num > 0:
            result.append(num)

    return result


numbers = [10, -5, 20, -3, 0, 7]

print(positive_numbers(numbers))