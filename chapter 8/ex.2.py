import sys

args = sys.argv[1:]
total_mode = False

if args and args[0] == "-t":
    total_mode = True
    args = args[1:]

total_lines = 0
total_words = 0
total_chars = 0

for filename in args:
    with open(filename, "r") as file:
        lines = file.readlines()

    line_count = len(lines)
    word_count = 0
    char_count = 0

    for line in lines:
        word_count += len(line.split())
        char_count += len(line)

    if total_mode:
        total_lines += line_count
        total_words += word_count
        total_chars += char_count
    else:
        print("File:", filename)
        print("Lines:", line_count)
        print("Words:", word_count)
        print("Characters:", char_count)

if total_mode:
    print("Total Lines:", total_lines)
    print("Total Words:", total_words)
    print("Total Characters:", total_chars)