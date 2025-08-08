student = {
    "name": "John",
    "age": 20,
    "grade": "A"
}
print(student["name"])

product = {
    "name": "Laptop",
    "price": 999.99,
    "stock": 50
}
product["price"] = 899.99
print(product)

employee = {
    "name": "Alice",
    "position": "Manager"
}
employee["salary"] = 50000
print(employee)

inventory = {
    "apple": 10,
    "banana": 5,
    "orange": 8
}
del inventory["banana"]
print(inventory)

person = {
    "name": "Bob",
    "age": 25,
    "city": "New York"
}
person_copy = person.copy()
print(person_copy)

family = {
    "child1": {
        "name": "Emma",
        "age": 5
    },
    "child2": {
        "name": "Emma",
        "age": 7
    },
    "child3": {
        "name": "Emma",
        "age": 9
    },
}
print(family["child2"]["age"])

car = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2020
}
print(car["model"])

settings = {
    "volume": 50,
    "brightness": 75,
    "language": "English"
}
settings["language"] = "Spanish"
print(settings)

scores = {
    "math": 90,
    "science": 84,
    "english": 88
}
del scores["science"]
print(scores)

menu = {
    "starter": "Souo",
    "main_course": "Steak",
    "dessert": "Ice Cream"
}
print("appetizer" in menu)

config = {
    "theme": "dark",
    "language": "english",
    "timezone": "UTC",
}
config.clear()
print(config)

phone_book = {
    "Alice": "2345678",
    "Bob": "987654",
    "Charlie": "67897654"
}
print(phone_book.items())
print(phone_book)

grades = {
    "math": "A",
    "science": "B",
    "history": "C"
}
print(list(grades.keys()))

employee = {
    "name": "David",
    "position": "Engineer",
    "salary": 70000,
}
print(list(employee.values()))

game = {
    "title": "Minecraft",
    "genre": "Sandbox",
    "rating": 4.5
}
print(list(tuple(game)))