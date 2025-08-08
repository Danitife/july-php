# num = 9
# if num % 2 == 0:
#     print(f"{num} is even")
# else:
#     print(f"{num} is odd")

# name = "Ola"
# if name[-1] == "a":
#     print(f"{name} ends with 'a'")
# else:
#     print(f"{name} does not end with 'a'")
# # if(name.endswith("a")):
# #     print(f"{name} ends with 'a'")
# # else:
# #     print(f"{name} does not end with 'a'")

# score = 51
# if score < 30:
#     print("Fail")
# elif score >= 30 and score <= 50:
#     print("Pass")
# else:
#     print("Weldone")

# has_raincoat = True
# has_umbrella = False
# if has_raincoat and has_umbrella:
#     print("You are well protected from the rain")
# elif has_raincoat or has_umbrella:
#     print("You are protected from the rain")
# else:
#     print("You are not protected from the rain")

# names = ["Bola", "Kunle"]
# if names:
#     print(f"Hello {", ".join(names)}")
# else:
#     print("No one to greet")

# first_name = input("Enter your first name: ").strip()
# if not first_name:
#     print("You must enter a first name")
# else:
#     print(f"Hello {first_name}")


# mode = input("Enter a mode: ").strip().lower()
# if mode == "manual":
#     print(f"Mode {mode} is activated")
# elif mode == "automatic":
#     print(f"Mode {mode} is activated")
# elif mode == "off":
#     print(f"Mode {mode} is activated")
# else:
#     print("The mode is off")

# age = int(input("Enter your age: "))
# if age >= 18:
#     print("You are of voting age")
# else:
#     print("You cannot vote yet")

# digit = int(input("Enter a number divisible by 5: "))
# if digit % 5 == 0:
#     print(digit % 5 == 0)
# else:
#     print(digit % 5 == 0)

# temperature_in_celcius = int(input("Enter a temperature in celcius: "))
# if temperature_in_celcius >= 30:
#     print("It's hot! Wear light clothes")
# elif 20 <= temperature_in_celcius <= 29:
#     print("It's warm! A t-shirt should be fine")
# elif 10 <= temperature_in_celcius <= 19:
#     print("It's a bit chilly. Wear a jacket")
# elif temperature_in_celcius < 10:
#     print("It's cold! Wear a coat and stay warm.")
    
# ----------------------------------MORE EXERCISES---------------------------------------------
# Exercise 1: Login Verification
# Ask the user to enter a username and password.
# If both match the expected values, print "Login successful".
# Otherwise, print "Invalid credentials".
# Sample input: user123 pass123
# Sample output: "Login successful"
# Sample input: user123 wrongpass
# Sample output: "Invalid credentials"

# username = input("Enter your username: ").strip()
# password = input("Enter your password: ").strip()
# if username == "user123" and password == "pass123":
#     print("Login successful")
# else:
#     print("Invalid credentials")


# Exercise 2: ATM Withdrawal Conditions
# Ask the user how much they want to withdraw.
# - If amount is more than 100000, print "Limit exceeded"
# - If amount is not a multiple of 100, print "Amount must be multiple of 100"
# - If amount is valid, print "Processing withdrawal of [amount]"
# Sample input: 250
# Sample output: "Processing withdrawal of 250"

# withdrawal_amount = int(input("Withdrawal amount: "))
# if withdrawal_amount > 100000:
#     print("Limit exceeded")
# elif withdrawal_amount % 100 != 0:
#     print("Amount must be multiple of 100")
# else:
#     print(f"Processing withdrawal of {withdrawal_amount}")

# Exercise 3: Check Two strings Have the Same Last character
# Write a program that takes two strings and checks if they end in the same character.
# Sample input: Fine wine
# Sample output: "Same last character"
# Sample input: Hello Nina
# Sample output: "Different last characters"
    
two_value_input = input("Enter two characters: ").split()
# first_char = two_value_input[0]
# second_char = two_value_input[1]
# if first_char[-1]
input1, input2 = two_value_input
if input1[-1] == input2[-1]:
    print("Same last character")
else:
    print("Different last character")
# ----------------------------------MORE EXERCISES---------------------------------------------