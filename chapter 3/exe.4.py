words = set()

while True:
    text = input("enter text: ")

    if text == "end":
        break

    for word in text.split():
        words.add(word)

print(sorted(words))
print("number of unique words:", len(words))