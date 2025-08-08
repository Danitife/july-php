# is_raining = False

# if is_raining:
#     print("Carry an umbrella")
# else:
#     print("Enjoy the sunshine")


# num1 = 100
# num2 = 100

# if num1 > num2:
#     print("num1 is greater than num2")
# elif num1 == num2:
#     print("num1 and num2 are equal")
# else:
#     print("num1 is less than or equal to num2")


# print("this will run regardless")



# 1. Define the following variable
# num = 10
# # Print "9 is even" if num is even, else, print "9 is odd" if it is not even

# if num % 2 == 0:
#     print(f"{num} is even")
# else:
#     print(f"{num} is odd")


# 2. Define the following variable
# name = "Ola"
# # if name.endswith("a"):
# if name[-1] == "a":
#     print("It ends with a")
# else:
    # print("it doesn't end with a")
# Print "It ends with a" if name ends with "a", otherwise, print "it doesn't end with a"

# 3. Define the following variable
# score = -5
# if 0 <= score < 30:
#     print("Fail")
# # elif score >= 30 and score < 50:
# elif 30 <= score < 50:
#     print("Pass")
# elif score >= 50:
#     print("Well done")
# else:
#     print("Invalid score")





# If the person either has an umbrella or has a raincoat, print "You are protected from the rain"
# Else, if the person has both an umbrella and a raincoat, print "You are WELL protected from the rain"
# Otherwise, if they have neither, print "You are NOT protected from the rain."

# has_raincoat = True
# has_umbrella = True

# if has_raincoat and has_umbrella:
#     print("You are well protected from the rain")
# elif has_raincoat or has_umbrella:
#     print("You are protected from the rain")
# else:
#     print("You are not protected from the rain")


# import string

# alphabets = string.ascii_letters

# name = input("Enter your name: ").strip()


# # if name != "":
# if name:
#     if name.isalpha():
#         print(f"Hello, {name}")
#     else:
#         print("Invalid name entered. Name must contain only letters.")
# else:
#     print("Hello, Anonymous")

# names = ["Winnie", "James", "Ella"]
# # print(str(names)[1])  # wrong
# print(", ".join(names))



# OR


# import string

# alphabets = string.ascii_letters

# name = input("Enter your name: ").strip()

# if not name:
#     print("Name must not be blank")
# else:
#     if set(name).issubset(set(alphabets)):
#         print(f"Hello, {name}")
#     else:
#         print("Hello, Anonymous")


# names = []
# # If names is empty, print "No one to greet"
# # otherwise if name is not empty e.g:
# # names = ["Winnie", "James", "Ella"]
# # print("Hello, Winnie, James, Ella")

# if not names:
#     print("no one to greet")
# else:
#     print(f"Hello, {", ".join(names)}")



# Collect the first_name of the user.
# If first_name is blank, print "You must enter a first name"


# first_name = input("Enter your first name:").strip()

# if not first_name:
#     print("you must enter a first name")


# Guido Van Rossum

# is_young = False
# print("You are young" if is_young else "You are old")
# print("You are young") if is_young else print("You are old")


# is_male = False
# pronoun = "He" if is_male else "She"
# print(f"Pronoun is {pronoun}")


# age = 19
# is_male = True

# if is_male:
#     if age >= 18:
#         print("You are male and you can vote")
#     else:
#         print("You are male but you are not of age to vote")
# else:
#     print("Women cannot vote")


# is_male = True
# if is_male:
#     # to do: add code here
#     pass
# print("Some other code")

# Exercise 1
# You have a variable `mode` supplied by the user which can be "manual", "automatic", or "off". Write an if statement that prints "Manual mode activated" if mode is "manu


# Exercise 2
# Ask the user to enter their age, and if they are 18 or above, print "you are of voting age"
# otherwise, print "you cannot vote yet"


# Exercise 3
# Ask the user to enter a number, and print True if the number is divisible by 5 exactly.
# Otherwise, print False.


# Exercise 4
# Ask the user to enter the temperature in Celsius.
# If the temp is 30 or more then print "It's hot! Wear light clothes"
# If the temp is between 20 and 29, print "It's warm. A t-shirt should be fine"
# If the temp is between 10 and 19, print "It's a bit chilly. Wear a jacket"
# If the temp is below 10, print "It's cold! Wear a coat and stay warm."