def outer():

    def inner(a, b):
        return a + b

    return inner


result = outer()

print(result(10, 20))