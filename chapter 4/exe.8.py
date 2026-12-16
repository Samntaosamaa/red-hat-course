def outer(a, b):

    def inner():
        return a + b

    return inner


result = outer(10, 20)

print(result())