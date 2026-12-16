def outer():
    return lambda a, b: a + b


result = outer()

print(result(10, 20))