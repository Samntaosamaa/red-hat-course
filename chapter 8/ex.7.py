import sys

names = {}

for filename in sys.argv[1:]:
    with open(filename, "r") as file:
        for line in file:
            name = line.strip()

            if name in names:
                names[name] += 1
            else:
                names[name] = 1

for name, count in names.items():
    print(name, count)