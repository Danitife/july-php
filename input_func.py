# f_n = float(input("First Number :"))
# s_n = float(input("Second Number :"))
# t_n = float(input("Third Number :"))

# print(f_n * s_n * t_n)

# first_name = input("First Name: ")
# last_name = input("Last Name: ")
# email = input("Email: ")
# phone = input("Phone: ")
# address = input("Home Address: ")
# age = int(input("Age: "))
# current_year = 2025
# year_of_birth = current_year - age

# print(f'''
# ******************************************************
# ****************BIO DATA******************************
# First Name: {first_name}
# Last Name: {last_name}
# Email: {email}
# Phone Number: {phone}
# Home Address: {address}
# Year of birth = You were born in{year_of_birth}
# ''')

# Write a program that accepts an emai then displays the domain of the email

domain = input("Enter your url here: ")
domain = domain.split('@')
add_htps = print(f"https://{domain[-1]}")
# print(domain[-1])
# domain = domain[]