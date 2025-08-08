institute = "SQI College of I.C.T"
print(institute[3] + institute[-1])

# Slicing
# Syntax => your_string[start_index ; end_index : step => by default it's 1 but it can jump the string by the number specified]
print(institute[3:])
print(institute[0 : 6 : 2])
print(institute[4:])
print(institute[:4])
print(institute[-4 : -6 : -1])

# Reverse a string
print(institute[: : -1])

# strip => is used to remove white spaces, we have rstrip and lstrip to remove white spaces in both left right of the string
# lower
# upper
# replace takes in two values (the character you want to change, and the character you want to change it with)
# len => returns the lenght of the string
# count => returns an integer of the number of a certain word in a string
# index => 
# title => capitalize every first letter in a strig