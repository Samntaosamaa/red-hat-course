import json
import re

with open("json/cyclone", "r") as file:
    text = file.read()

words = re.findall(r"\b\w+\b", text.lower())

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

with open("word_count.json", "w") as file:
    json.dump(frequency, file, indent="\t")

most_common = max(frequency, key=frequency.get)

print(most_common, "occurred", frequency[most_common], "times")