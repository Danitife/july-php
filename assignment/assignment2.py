from datetime import datetime
# 1
name = input("What is your name? ")
print(f"Hello, {name}!")

# 2
current_year = datetime.now().year
dob = input("What year were you born? ")
age = current_year - int(dob)
print(f"You are {age} years old")

#3
fav_color = input("What is your favorite color? ")
print(f"Your favorite color is {fav_color}.")

# 4
actual_word = input("Write a word that reads the same backwards: ")
palindrome = actual_word[::-1] == actual_word
print(palindrome)

# 5
password = input("Enter your password: ")
# min_pass_check = len(password) <= 8 and len(password) >= 30
min_pass_check = 8 <= len(password) <= 30
# print("Your password is too short" if min_pass_check else "Your password is long enough")
print(f"It is {min_pass_check} that your password {password} ")


# 6
weight = input("What is your weight(kg)? ")
height = input("What is your height(m)? ")
BMI = int(weight) / int(height ** 2)
print(f"Your BMI is {BMI:.2f}") 

# Mat Lib
person_in_room1 = input("Name of person: ")
number1 = input("Number 1: ")
adjective1 = input("Provide an adjective: ")
color1 = input("Give a color name: ")
noun1 = input("A noun: ")
type_of_food1 = input("A plural type of food: ")
noun2 = input("A noun: ")
verb1 = input("A verb ending in (ing): ")
article_of_clothing = input("An article of clothing: ")
adjective2 = input("Provide an adjective: ")
number2 = input("Number 2: ")
person_in_room2 = input("Name of person: ")
noun3 = input("A noun: ")
person_in_room3 = input("Name of person: ")
occupation = input("An occupation: ")
print(f'''
    My name is {person_in_room1} and I am {number1} years old. If I were the president, I'd do a wholebunch of {adjective1} things.
    1. I would drive the biggest {color1} car in the country. And that car would go faster than any other {noun1} in the world!
    2. Everyone would eat pepperoni {type_of_food1} for dinner.
    3. I would live in a staue of {noun2} and build a {verb1} pool at her feet.
    4. I would wear a/an {article_of_clothing} on my head, and everyone would say I look {adjective2} a celebrity.
    5. School would be open only {number2} days of a year.
    6. I would give my friends the best job, I would nominate {person_in_room2} to be secretary of (the) {noun3}, and {person_in_room3} could be vice {occupation}!
''')

# Mad Lbs 2
term_of_endearment = input("Term of endearment: ")
first_name = input("Enter a name: ")
last_name = input("Enter a name: ")
place1 = input("Enter a city")
days_of_the_week = input("Enter a day in a week: ")
adjective3 = input("Provide an adjective: ")
color2 = input("Enter a color name: ")
item_of_clothing = input("Enter a clothing material: ")
number3 = input("Enter a number: ")
verb2 = input("Enter a verb: ")
verb3 = input("Enter a verb: ")
verb4 = input("Enter a verb: ")
verb5 = input("Enter a verb: ")


print(f'''
    Hey, {term_of_endearment}. It's me. What's up? You know, {first_name}. {first_name} {last_name}. From the {place1}. Two {days_of_the_week} ago. I was {adjective3} guy in the {color2} parachute {item_of_clothing}. I paid the bus boy {number3} dollars to {verb2} me your information. I was wondering if maybe you'd like to {verb3} out with me. Please don't call the {verb4} department. Alright, I'll {verb5}. So, that's a no, right?
''')


