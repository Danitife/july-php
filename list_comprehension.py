# bodies_of_water = ("stream", "river", "ocean", "pond", "pool", "spreeing", "dam", "lake")
# count_ees = 0
# includes_ees = [body.lower().count("e") for body in bodies_of_water]
# print(includes_ees)

# string = input("Enter the string: ").lower()
# substring = input("Enter the substring you want to count in the string: ").lower()
# count = 0
# for letter in string:
#     if substring == letter:
#         count += 1
# print(f"{substring} occured {count} times")

# places_in_lag = ["Lekki", "Magodo", "Ojuelegba", "Ojota", "Mile 2", "Oshodi"]
# vowel_places_in_lagos = [place for place in places_in_lag if place.lower().startswith(("a", "e", "i", "o", "u"))]
# print(vowel_places_in_lagos)

# words = ["apple", "banana", "Kiwi", "pear"]
# each_word_lenght = [len(word) for word in words]
# print(each_word_lenght)

# weather_terms = ["sun", "cloud", "sky", "moon", "star"]
# start_with_s = [term for term in weather_terms if term.lower().startswith("s")]
# print(start_with_s)

# nums = [3, 6, 9, 12]
# double_num = [num*2 for num in nums]
# print(double_num)

commands = ["go", "on", "ride", "stop", "yes"]
over_three_letters = [command for command in commands if len(command) > 3]
print(over_three_letters)