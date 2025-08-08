setA = {"a", "b", "c"}
setB = {"c", "d", "e"}
print(setA.intersection(setB))

prime_numbers = {2, 3, 5, 7}
prime_numbers.update({11})
print(prime_numbers)

odd_numbers = {1, 3, 5, 7, 9}
# odd_numbers.discard(3)
odd_numbers.pop()
print(odd_numbers)

vowels = {"a", "e", "i", "o", "u"}
vowels.clear()
print(vowels)

letters = {"a", "b", "c"}
other_letters = {"b", "c", "d"}
# print(letters.difference(other_letters))
# print(letters - other_letters)
print(letters.symmetric_difference(other_letters))

tech_brands = {"Apple", "Google", "Microsoft"}
other_tech_brands = {"Amazon", "Facebook"}
tech_brands.update(other_tech_brands)
print(tech_brands)

students = {"Alice", "Bob", "Charlie", "David"}
students.remove("Charlie")
print(students)
# students.remove("Eve")
# print(students)

numbers_list = [1, 2, 3, 4, 4, 5, 5]
numbers_set = set(numbers_list)
print(numbers_set)

text = "hello"
text_set = set(text)
print(text_set)

vehicles = {"car", "bike", "bus", "train"}
print(len(vehicles))

gadgets = {"laptop", "smartphone", "tablet", "smartwatch"}
print(len(gadgets))