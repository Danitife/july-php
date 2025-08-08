fruits = ["apple", "banana", "orange"]
print(fruits[0])

colors = ["red", "green", "blue"]
print(colors[-1])

numbers = [1,2,3,4,5,6,7,8,9,10]
print(numbers[3:7])

alphabets = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
print(alphabets[-3:])

ages = [20,30,40]
ages[1] = 35
print(ages)

grades = ["A","B","C","D"]
grades[1], grades[2], grades[3] = ["X", "X", "X"]
# grades[1:4] = ["X", "X", "X"]
print(grades)

cities = ["New York", "London", "Paris"]
# cities.append("Tokyo")
cities.insert(0,"Tokyo")
print(cities)

fruits = ["apple", "banana", "cherry"]
print(len(fruits))

prices = [10.5, 20.0, 15.75]
print(type(prices[0]))

mixed = [10, "apple", True]
print(mixed)

tuple_data = "a", "b", "c"
print(list(tuple_data))

books = ["Python", "Java"]
books.append("Javascript")
print(books)

names = ["Alice", "Bob", "Eve"]
names.insert(1, "Charlie")
print(names)

list1 = [1, 2, 3, 4, 5, 6]
list2 = [1, 2, 3, 4, 5, 6]
list1.extend(list2)
print(list1)

students = ["Alice", "Bob"]
students_tuple = ("Charlie", "David")
list(students_tuple)
students.extend(students_tuple)
print(students)

colors = ["red", "green", "blue"]
colors.remove("green")

numbers = [10, 20, 30, 40]
del numbers[2]
print(numbers)

fruits = ["apple", "banana", "cherry"]
fruits = []
print(fruits)

names = ["Zoe", "Alice", "Bob"]
names.sort()
print(names)

ages = [25, 35, 20]
ages.sort(reverse=True)
print(ages)

words = ["Apple", "banana", "Orange"]
words.sort(key=str.lower)
print(words)

numbers = [1, 2, 3, 4]
numbers.reverse()
print(numbers)

letters = ["a", "b", "c", "d"]
print(letters[::-1])

original = ["one", "two", "three"]
dup = original.copy()
print(dup)

list1 = ["a", "b"]
list2 = ["c", "d"]
added_list = list1+list2
print(added_list)

data = [
    ["Alice", 25, ["Math", "Physics"]],
    ["Bob", 30, ["Chemistry", "Biology"]],
    ["Charlie", 35, ["History", "Geography"]]
]
print(data[0][-1][1])

records = [
    ["New York", [10, 20, 30]],
    ["San Francisco", [40, 50, 60]],
    ["Austin", [70, 80, 90]]
]
print(records[1][-1][0])

group = [
    ["Ayo", ["Female", 12]],
    ["Ben", ["Male", 9]]
]
ayo = group[0]
ben = group[1]
print(f"There is {ayo[1][0][1:2]} in {ayo[0]}'s gender and {ben[0]} is {ben[1][-1]} years old")

records = [
    ["Tobi", ["Male", [6]]],
    ["Nina", ["Female", [7]]]
]
tobi = records[0]
nina = records[1]
print(f"There is {nina[1][0][-2:-1]} in {nina[0]}'s gender and {tobi[0]} is {tobi[1][-1][0]} years old")

robot_grid = [
    ["R2", ["battery", [98]]],
    ["R5", ["status", "active"]],
    ["X1", [["joint", "loose"], "error"]]
]
print(robot_grid[-1][-1][0][1][1:3], robot_grid[0][-1][-1][0])

playlist = [
    ["Jazz", ["Take Five", 5.24]],
    ["Pop", ["Blinding Lights", 3.20]],
    ["Rock", ["Bohemian Rhapsody", 5.55]]
]
jazz = playlist[0]
print(f"There is {jazz[1][0].split(" ")[1]} in {jazz[1][0]} and the duration is {jazz[1][-1]}mins")

animals = [
    ["Elephant", ["Herbivore"]],
    ["Tiger", ["Carnivore"]],
    ["Frog", ["Amphibian"]]
]
print(animals[1][-1][0][5:6], animals[-1][-1][0][0])