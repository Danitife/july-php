# Print numbers from 1 to 5
# Expected Output:
# 1
# 2
# 3
# 4
# 5
# i = 0
# while i < 5:
#     print(i)
#     i += 1

# Print "Hello" 3 times
# Expected Output:
# Hello
# Hello
# Hello
# i = 0
# while i < 3:
#     print("Hello")
#     i += 1

# Print only even numbers from 2 to 10 (do not use += 2)
# Expected Output:
# 2
# 4
# 6
# 8
# 10
# i = 0
# while i < 10:
#     i += 1
#     if i % 2 == 0:
#         print(i)

# Print numbers in reverse from 5 to 1 using a while loop.
# Expected Output:
# 5
# 4
# 3
# 2
# 1

# i = 5
# while i >= 1:
#     print(i)
#     i -= 1

# Print numbers from 1 to 10, but skip number 5 - do not use "continue" statement. 
# Expected Output:
# 1
# 2
# 3
# 4
# 6
# 7
# 8
# 9
# 10

# i = 1
# while i <= 10:
#     if i == 5:
#         i += 1
#     else:
#         print(i)
#         i += 1

# i = 1
# while i <= 10:
#     if i != 5:
#         print(i)
#     i += 1

# Print a square of stars
# Ask the user to enter a number
# Example 1:
# Input: 3

# Output:
# ***
# ***
# ***
# number = int(input("Enter a number: "))
# i = 0
# while i < number:
#     print("*" * number)
#     i += 1

# Print a right triangle of stars
# Ask the user to enter a number
# Example:
# Input: 4

# Output:
# *
# **
# ***
# ****

# number = int(input("Enter a nnumber: "))
# i = 1
# while i <= number:
#     print("*" * i)
#     i += 1

# Print a countdown
# Ask the user to enter a number where they want to start the countdown from.
# Example:
# Input: 5

# Output:
# 5
# 4
# 3
# 2
# 1
# Go!
# number = int(input("Enter a number: "))
# while number > 0:
#     print(number)
#     number -= 1
# print("Go!")

# Print "1" ten times on the same line using a while loop
# Expected Output:
# 1111111111
# i = 0
# plenty_one = ""
# while i < 10:
#     plenty_one += "1"
#     i += 1
# print(plenty_one)

# i = 0
# plenty_one = []
# while i < 10:
#     plenty_one.append("1")
#     i += 1
# print("".join(plenty_one))

# Print a list of the first 12 multiples of 3 starting from 3
# i = 1
# multiples_of_three = []
# while i < 12:
#     multiples_of_three.append(3 * i)
#     i += 1
# print(multiples_of_three)


# ----------------------------SECOND ASSIGNMENT ----------------------------------
# Write a program that uses a while loop to print numbers from 1 to 10.
# i = 0
# while i < 10:
#     print(i)
#     i += 1

# Write a program that takes an integer n from the user and calculates the sum of all 
# natural numbers up to n using a while loop. e. G if n is 5, do 1+2+3+4+5 (15).

# number = int(input("Enter a number: "))
# total = 0
# i = 0
# while i <= number:
#     total += i
#     i += 1
# print(total)

# Write a program that generates a random secret number between 1 and 50. Use a while loop to allow 
# the user to guess the number with a maximum of 5 attempts. Provide hints if the guess is too high or too low. E.g. if the secret num is 35, and the user guesses 42, their guess is too high. If they guess lower than 35, their guess is too low.
# random_number = 35
# max_attempt = 5
# attempt = 0
# while attempt < max_attempt:
#     guess = int(input("Enter your guess: "))
#     if guess != random_number and guess < random_number:
#         print(f"Your guess is too low.")
#         attempt += 1
#         continue
#     elif guess != random_number and guess > random_number:
#         print("Your guess is too high.")
#         attempt += 1
#         continue
#     else:
#         print("You guessed right!")
#         break

# Write a program that keeps asking the user for a password until they enter the correct one. The correct password is `secret`.
# password = "secret"
# while True:
#     guess = input("Enter your password: ").strip()
#     if guess == password:
#         print("You guessed right!")
#         break
#     print("Incorrect password. Try again!") 
#     continue

# Write a program that takes an integer input from the user and uses a while loop to print a countdown from that number to zero.
# number = int(input("Enter a number: "))
# while number > -1:
#     print(number)
#     number -= 1

# Write a program that takes an integer n from the user and uses a while loop to print all even numbers from 1 to n.
# number = int(input("Enter a number: "))
# i = 1
# while i <= number:
#     if i % 2 == 0:
#         print(i)
#         i += 1
#     else:
#         i += 1

# Write a program that takes two integers, base and exponent, from the user and uses a while loop to calculate base raised to the power of exponent.
# Sample Input:
# Enter the base: 2
# Enter the exponent: 3

# base_number = int(input("Enter the base number: "))
# exponent_number = int(input("Enter the exponent number: "))
# i = 0
# result = 1
# while i < exponent_number:
#     result *= base_number
#     print(f"{base_number} base_number")
#     print(f"{exponent_number} exponent_number")
#     print(f"{result} result")
#     i += 1
# print(f"{result} result")

# Write a program that takes a string input from the user and uses a while loop to count the number of vowels (a, e, i, o, u) in the string.
# word = input("Enter a word: ").lower()
# vowels = "aeiou"
# i = 0
# count = 0
# while i < len(word):
#     if word[i] in vowels:
#         count += 1
#     i += 1
# print(count)

# Write a program that takes a string input from the user and uses a while loop to reverse the string.
# Do not use slicing or reversed().
# word = input("Enter a word: ")
# reversed_word = ""
# i = 0
# j = len(word)-1
# while i < len(word):
#     reversed_word += word[j]
#     i += 1
#     j -= 1
# print(reversed_word)

# Write a program that takes comma-separated integers from the user, converts that
# 	to a tuple and uses a while loop to find the minimum value in the tuple. Do not 
#       Use the min() function.
# numbers = input("Enter comma-separated integers: ")
# numbers = numbers.split(",")

# # numbers = [int(num) for num in numbers]
# i = 0
# while i < len(numbers):
#     numbers[i] = int(numbers[i])
#     i += 1
# print(numbers)




# ========================= THIRD ASSIGMENT ================================================
#     Write a program that simulates a grocery store checkout. The user should enter the prices of items until they decide to stop. The program should calculate and display the total cost.
# Sample Input and Output:
# Enter item price: 2.99
# Enter another item? (yes/no): yes
# Enter item price: 5.49
# Enter another item? (yes/no): no
# Total cost: 8.48

# total_cost = 0.00
# while True:
#     item_price = float(input("Enter item price: "))
#     total_cost += item_price
#     another_item = input("Do you want to enter aother item? ").strip().lower()
#     if another_item != "yes":
#         break
# print(total_cost)

# Write a program that continuously prompts the user to enter a password until they enter a valid one. A valid password must be at least 8 characters long and have a maximum of 25 characters.
# Sample Input and Output:
# Enter password: hello
# Password must be at least 8 characters long and have a maximum of 25 characters.
# Enter password: mysecretpasswordisasecret
# Password accepted.

# while True:
#     password = input("Enter your password: ")
#     # if 8 < len(password) < 25:
#     if len(password) < 8 or len(password) > 25:
#         print("Password must be at least 8 characters long and have a maximum of 25 characters.")
#         continue
#     print("Password accepted")
#     break

# Write a program that asks for the user's age and keeps prompting them until they 
# 	enter a valid age (greater than or equal to 0).
# 	Sample Input and Output:
# 	Enter your age: -5
# 	Invalid age. Please enter a valid age.
# 	Enter your age: 25
# 	Age accepted.

# while True:
#     age = int(input("Enter your age: "))
#     if age <= 0:
#         print("Enter a valid age")
#         continue
#     print("Age accepted")
#     break

#  5. 	Write a program that tracks the inventory of items in a store. The user should be able 
# 	to add or remove items and the program should display the current inventory after each
# 	operation. The program stops when the user decides to exit.
# 	The current store inventory is {‘eggs’: 40, ‘fish’: 200, ‘bread’: 343, ‘yam’:2}
# 	Sample Input and Output:
# 	Enter operation (add/remove/exit): add
# Enter item: eggs
# Enter quantity: 10
# Current inventory: {'eggs': 50, 'fish': 200, 'bread': 343, 'yam': 2}
# Enter operation (add/remove/exit): remove
# Enter item: fish
# Enter quantity: 50
# Current inventory: {'eggs': 50, 'fish': 150, 'bread': 343, 'yam': 2}
# Enter operation (add/remove/exit): exit

current_store_inventory = {"eggs": 40, "fish": 200, "bread": 343, "yam":2}
while True:
    operation = input("Enter operation (add/remove/exit): ").strip().lower()
    if operation == "exit":
        print(current_store_inventory)
        break

    if operation == "add":
        new_item = input("Enter new item: ").strip().lower()
        item_quantity = int(input("Enter item quantity: "))
        if not new_item:
            print("Invalid inventory value")
            continue
        current_store_inventory[new_item] = item_quantity
        print(current_store_inventory)
    elif operation == "remove":
        remove_item = input("Enter item you want to remove: ").strip().lower()
        if remove_item not in current_store_inventory:
            print("Item does not exist")
            continue
        del current_store_inventory[remove_item]
        print(current_store_inventory)
        continue