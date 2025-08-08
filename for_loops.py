# colors = ('white', 'black', 'red', 'green', 'blue', 'yellow', 'magenta', 'cyan')
# for color in colors:
#     # print(f'\033[{31}m{color}\033[0m', end=' ')
#     print(color)
#     print(f"I love {color}")

# states_and_capitals = {"Ogun": "Abeokuta", "Delta": "Asaba", "Anambra": "Awka"}
# for state, capital in states_and_capitals.items():
#     print(f"The capital of {state} is {capital}")


# actions = ["run", "sleep", "skip", "stop", "wake"]
# for idx, action in enumerate(actions, start=1):
#     print(f"{idx}. {action}")


# sentence = "I am learning python at SQI"
# for num in sentence.split(" "):
#     new_word = []
#     for idx, letter in enumerate(num):
#         # print(f"{idx} is the index and {letter} is the letter")
#         if idx % 2 == 0:
#             new_word.append(letter.upper())
#         else:
#             new_word.append(letter.lower())
#         print(new_word)

# number = int(input("Enter a number: "))
# i = 0
# while i <= 12:
#     print(f"{number} * {i} = {number * i}")
#     i += 1

number = int(input("Enter a number: "))
for i in range(1, 13):
    print(f"{number} * {i} = {number * i}")