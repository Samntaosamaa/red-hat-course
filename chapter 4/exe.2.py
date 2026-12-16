def get_longest_length(words):
    longest = 0

    for word in words:
        if len(word) > longest:
            longest = len(word)

    return longest


words = ["World", "Name", "Hi", "Orange"]

width = get_longest_length(words)

for word in words:
    print(word.rjust(width))