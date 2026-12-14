low = int(input("enter lower limit: "))
high = int(input("enter higher limit: "))
step = int(input("enter step: "))

for i in range(low, high + 1, step):
    print(i)