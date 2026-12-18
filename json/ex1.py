import json

with open("books.json", "r") as file:
    books = json.load(file)

while True:
    title = input("Enter book title (q to quit): ")

    if title == "q":
        break

    found = False

    for book in books:
        if book["title"] == title:
            print("Year:", book["year"])
            print("Pages:", book["pages"])
            print("Language:", book["language"])
            print("Author:", book["author"])
            print("Country:", book["country"])

            found = True
            break

    if not found:
        print("Book not found")