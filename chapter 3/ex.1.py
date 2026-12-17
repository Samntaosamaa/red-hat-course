first = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
second = ["day", "day", "sday", "nesday", "rsday", "day", "urday"]

new = []

for i in range(len(first)):
    new.append(first[i] + second[i])

print(new)
