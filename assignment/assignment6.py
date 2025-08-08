# Collect two numbers as input from the user and assign as variables, a and b, write an if 
# statement that prints "a and b are both positive" if both a and b are positive, prints 
# "Only one is positive" if one of them is positive, and prints "Neither is positive" if 
# neither is positive.
# a = int(input("Enter a number: "))
# b = int(input("Enter another number: "))
# if a > 0 and b > 0:
#     print("a and b are both positive")
# elif a > 0 or b > 0:
#     print("Only one is positive")
# else:
#     print("Neither is positive") 

# Collect three numbers x, y and z as a comma separated string input from the user and print "Increasing order" if they are in STRICTLY increasing order, "Decreasing order" if they are in STRICTLY decreasing order, and "Neither" otherwise.
# x, y, z = map(int, input("Enter three numbers: ").split(','))
# three_numbers = input("Enter three numbers: ")
# x,y,z = int(three_numbers[0]) , int(three_numbers[1]), int(three_numbers[2])
# if x < y and y < z:
#     print("Increasing order")
# elif x > y and y > z:
#     print("Decreasing order")
# else:
#     print("Neither")

# Write a program that reads a string called `palindrome` supplied through user input and checks if it is a palindrome. Print "Is a palindrome" if it is, otherwise print "Not a palindrome".
# word = input("Enter a word that is a palindrome: ").strip().lower().replace(" ", "")
# if word == word[::-1]:
#     print("Is a palindrome")
# else:
#     print("Not a palindrome")

# You have three variables: x, y, and z collected as 3 separate inputs from the user. Write an if statement that checks if exactly two out of the three variables are equal and prints "Two are equal" if this is true. Otherwise, print "All different" or "All same" accordingly.
# x, y, z = input("Enter a value: "), input("Enter the second value: "), input("Enter the last value: ")
# if x == y and x != z:
#     print("Two are equal")
# elif x == z and x != y:
#     print("Two are equal")
# elif x == y and x == y:
#     print("All same")
# else:
#     print("All different")

# Given three angles angle1, angle2, and angle3 collected as 3 separate inputs from the user, use if statements to check if they can form a valid triangle. Print "Valid triangle" if the sum of the angles is 180 degrees and all angles are greater than 0. Otherwise, print "Invalid triangle".
# angle1 = int(input("Enter the first angle: "))
# angle2 = int(input("Enter the second angle: "))
# angle3 = int(input("Enter the third angle: "))
# print(angle1 + angle2 + angle3)
# if angle1 + angle2 + angle3 <= (180-1) or angle1 + angle2 + angle3 > 180 or angle1 <= 0 or angle2 <= 0 or angle3 <= 0:
#     print("Invalid triangle")
# elif angle1 + angle2 + angle3 == 180:
#     print("Valid triangle")

# You have a single character variable `ch` supplied through user input. Write an if statement that prints "Vowel" if ch is a vowel (a, e, i, o, u, both uppercase and lowercase), and "Consonant" otherwise. Assume that the input is a single alphabet character.
# ch = input("Enter a character: ").strip()
# vowel = ["a", "e", "i", "o", "u"]
# if ch.lower() in vowel:
#     print("Vowel")
# else:
#     print("Consonant")

# Given a comma separated string input from the user of three colors color1, color2, and color3, write an if statement to check if all three colors are primary colors (red, blue, yellow). Print "All primary colors" if they are, otherwise print "Not all primary colors".
# colors = input("Enter three colors separated with a comma: ").split(',')
# color1, color2, color3 = colors[0], colors[1], colors[2]
# primary_colors = ["red", "blue", "yellow"]
# if color1.lower() in primary_colors and color2.lower() in primary_colors and color3.lower() in primary_colors:
#     print("All primary colors")
# else:
#     print("Not all primary colors")

# You have a variable `mode` supplied by the user which can be "manual", "automatic", or "off". Write an if statement that prints "Manual mode activated" if mode is "manual", "Automatic mode activated" if mode is "automatic", and "System is off" if mode is "off".
# mode = input("Enter a mode: ").strip().lower()
# if mode == "manual":
#     print(f"Mode {mode} is activated")
# elif mode == "automatic":
#     print(f"Mode {mode} is activated")
# elif mode == "off":
#     print(f"Mode {mode} is activated")
# else:
#     print("Invalid mode")

# Given a string `message` entered by the user, use if statements to check if the message contains any of the words "urgent", "important", or "immediate". If it contains any of these words, print "High priority message". Otherwise, print "Normal message".
# message = input("Enter a message: ").strip().lower().split(" ")
# if "urgent" in message or "important" in message or "immediate" in message:
#     print("High priority message")
# else:
#     print("Normal message")

# You have two variables, status1 and status2, provided through user input, each of 
# 	which can be "active", “inactive", or "pending". Write an if statement to print 
# 	"Both active" if both statuses are "active", "One active" if exactly one is "active",
# 	and "None active" if neither is "active".
# status1 = input("Enter the first status: ").strip().lower()
# status2 = input("Enter the second status: ").strip().lower()
# if status1 == "active" and status2 == "active":
#     print("Both active")
# elif status1 == "active" or status2 == "active":
#     print("One active")
# else:
#     print("None active")

# Given a string `filename` supplied by the user, write an if statement to check if the
# 	filename ends with “.jpg", ".png", or ".gif". Print "Image file" if it does, otherwise
# 	print "Not an image file".
# filename = input("Enter a filename: ").strip().lower()
# if filename.endswith(('.jpg', '.png', '.gif')):
#     print("Image file")
# else:
#     print("Not an image file")

# You have a variable `access_level` provided through user input which can be "admin",
# 	"user", or "guest". Write an if statement that prints "Full access" if access_level is
# 	"admin", "Limited access" if it is "user", and "No access" if it is "guest".
# access_level = input("Enter an access level: ").strip().lower()
# if access_level == "admin":
#     print("Full access")
# elif access_level == "user":
#     print("Limited access")
# elif access_level == "guest":
#     print("No access")
# else:
#     print("Invalid access level")

# Given a string `email` collected from the user, write an if statement to check if the
# 	email contains both "@" and 	"." characters. Print "Valid email" if it does, otherwise
# 	print "Invalid email".
# email = input("Enter your email : ").strip().lower()
# if "@" in email and "." in email:
#     print("Valid email")
# else:
#     print("Invalid email")

# You have a variable `day` provided by user input which can be any day of the week 
# 	(e.g., "Monday", "Tuesday", 	etc.). Write an if statement that prints "Weekend" if the
# 	day is "Saturday" or "Sunday", and "Weekday" if it is any other day.
# day = input("Enter a day of the week: ").strip().lower()
# weekend = ["saturday", "sunday"]
# weekday = ["monday", "tuesday", "wednesday", "thursday", "friday"]
# if day in weekend:
#     print("Weekend")
# elif day in weekday:
#     print("Weekday")
# else:
#     print("Invalid day")

# Write a program that takes three numbers (num1, num2, num3) as a comma-separated string 
# 	input from the user and prints the greatest number. Use conditional statements
# 	to determine which number is the greatest. Bonus point if you can do it without `else` 
# 	statements.
numbers = input("Enter three numbers separated by commas: ").strip().split(',')
num1, num2, num3 = int(numbers[0]),int(numbers[1]),int(numbers[2])
if num1 > num2 and num1 > num3:
    print(f"{num1} is the greatest")
elif num2 > num1 and num2 > num3:
    print(f"{num2} is the greatest")
elif num3 > num1 and num3 >num2:
    print(f"{num3} is the greatest number")