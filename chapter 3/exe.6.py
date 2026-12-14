words = {}

while True:
    text = input("enter text: ")

    if text == "end":
        break

    for word in text.split():
        if word in words:
            words[word] += 1
        else:
            words[word] = 1

print("sorted by word:")

for word in sorted(words):
    print(word, words[word])

print("sorted by frequency:")

for word in sorted(words, key=words.get):
    print(word, words[word])