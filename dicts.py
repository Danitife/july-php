# bank_record = {
#     "Winnie": {
#         "account number": "123456789",
#         "balance": 23456,
#         "bank": "Opay",
#         "is_savings_account": True
#     },
#     "Daniel": {
#         "account number": "987654",
#         "balance": 7689,
#         "bank": "Monie Point",
#         "is_savings_account": True
#     },
#     "Olaitan": {
#         "account number": "987689987",
#         "balance": 2345,
#         "bank": "Kuda",
#         "is_savings_account": True
#     },
# }
# user_details = input("Enter user name: ").strip()
# request_field = input("Request for Balance, Account number, bank or if it's a savings account: ").strip()

# print(bank_record[user_details][request_field])

# Creating a new record


# Update a record
# update_user = input("Which user do you want to update? ").strip()
# update_field = input("Which field do you want to update? the balance , account_number, or bank: ").strip()
# print(f"Before: {bank_record[update_user][update_field]}")
# update_value = input("Enter the value you want to update with: ").strip()
# bank_record[update_user][update_field] = update_value
# print(f"After: {bank_record[update_user][update_field]}")

# my_dream_car = {
#     "brand": "Bugatti",
#     "manufacture_year": 2025,
#     "price": 1000000,
#     "is_electric": False
# }
# my_dream_car["color"] = "Black"
# my_dream_car["is_electric"]  = not my_dream_car['is_electric']
# my_dream_car["manufacture_year"] = 1987
# del my_dream_car["color"]
# print(my_dream_car)


# Access and print the name of the teacher of "class2".
# school = {
#     "class1": {
#         "students": ["Alice", "Bob"],
#         "teacher": "Mr. Smith"
#     },
#     "class2": {
#         "students": ["Charlie", "David"],
#         "teacher": "Ms. Johnson"
#     }
# }
# print(school.get("class2").get("teacher"))

# # Access and print the second employee in the "Engineering" department.
# company = {
#     "HR": ["Alice", "Bob"],
#     "Engineering": ["Charlie", "David"]
# }
# print(company.get("Engineering")[1])

# # Access and print the name of the second assistant.
# university = {
#     "faculty": {
#         "professors": ["Dr. Smith", "Dr. Brown"],
#         "assistants": ["Ms. Green", "Mr. White"]
#     },
#     "students": ["John", "Jane", "Alice", "Bob"]
# }

# print(university.get("faculty").get("assistants")[1])

# # Access and print the price of the third fruit.
# store = {
#     "fruits": [
#         {"name": "apple", "price": 0.5},
#         {"name": "banana", "price": 0.2},
#         {"name": "cherry", "price": 1.5}
#     ],
#     "vegetables": [
#         {"name": "carrot", "price": 0.3},
#         {"name": "lettuce", "price": 1.0},
#         {"name": "onion", "price": 0.4}
#     ]
# }
# print(store.get("fruits")[2].get("price"))
# #  5. 	Access and print the second non-fiction book.
# library = {
#     "fiction": ["1984", "To Kill a Mockingbird", "The Great Gatsby"],
#     "non-fiction": ["Sapiens", "Educated", "The Wright Brothers"]
# }
# print(library.get("non-fiction")[1])
# #  6. 	Access and print the age of the first child.
# family = {
#     "parents": ["John", "Jane"],
#     "children": [
#         {"name": "Tom", "age": 5},
#         {"name": "Lucy", "age": 8}
#     ]
# }
# print(family.get("children")[0].get("age"))
# # 7.	Access and print the name of the second main course.
# restaurant = {
#     "menu": {
#         "appetizers": ["soup", "salad"],
#         "main_courses": ["steak", "pasta"],
#         "desserts": ["cake", "ice cream"]
#     },
#     "staff": ["Chef A", "Chef B", "Waiter X", "Waiter Y"]
# }
# print(restaurant.get("menu").get("main_courses")[1])
# #  8. 	Access and print the department of the user of the first desk.
# workspace = {
#     "desks": [
#             {"user": "Alice", "department": "HR"},
#             {"user": "Bob", "department": "Engineering"}
#         ],
#     "equipment": {"computers": 20, "printers": 10}
# }
# print(workspace.get("desks")[0].get("department"))

# #  9. 	Access and print the name of the second designer.
# team = {
#     "developers": ["Dev A", "Dev B"],
#     "designers": ["Designer X", "Designer Y"],
#     "projects": ["Project 1", "Project 2"]
# }
# print(team.get("designers")[1])
# #  10. 	Access and print the second international destination.
# travel = {
#     "domestic": ["Boston", "Chicago"], 
#     "international": ["Paris", "Tokyo"], 
#     "expenses": {"flights": 1500, "hotels": 2000}
# }
# print(travel.get("international")[1])

movies = []
# friend1 = input("Enter your name: ").strip()
title1 = input("Enter the title of your favorite movie: ").strip()
duration1 = float(input("Enter the duration of the movie: "))
genre = input("What is the genre movie: ").strip()
movies.append({"title": title1, "duration": duration1, "genre": genre})

# friend1 = input("Enter your name: ").strip()
title2 = input("Enter the title of your favorite movie: ").strip()
duration2 = float(input("Enter the duration of the movie: "))
genre2 = input("What is the genre movie: ").strip()
movies.append({"title": title2, "duration": duration2, "genre": genre2})

# friend1 = input("Enter your name: ").strip()
title3 = input("Enter the title of your favorite movie: ").strip()
duration3 = float(input("Enter the duration of the movie: "))
genre3 = input("What is the genre movie: ").strip()
movies.append({"title": title3, "duration": duration3, "genre": genre3})
print(movies)