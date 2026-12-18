import sys

for filename in sys.argv[1:]:
    with open(filename, "r") as file:
        lines = file.readlines()

    line_count = len(lines)
    word_count = 0
    char_count = 0

    for line in lines:
        word_count += len(line.split())
        char_count += len(line)

    print("File:", filename)
    print("Lines:", line_count)
    print("Words:", word_count)
    print("Characters:", char_count)