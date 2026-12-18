import sys

file1 = sys.argv[1]
file2 = sys.argv[2]

with open(file1, "r") as f:
    names1 = set(f.read().splitlines())

with open(file2, "r") as f:
    names2 = set(f.read().splitlines())

common_names = names1 & names2

for name in common_names:
    print(name)