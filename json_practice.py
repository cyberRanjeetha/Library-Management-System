import json

book = {
    "title": "Python Basics",
    "author": "John",
    "book_id": 101
}

with open("books.json", "w") as file:
    json.dump(book, file, indent=4)

print("Book saved successfully")

with open("books.json", "r") as file:
    data = json.load(file)

print(data)
print(data["title"])
print(data["author"])
print(data["book_id"])


json_data = json.dumps(book)

print(json_data)