# Stage 1
confirmed_guests = ["Alice", "Charlie", "Eve", "Bob", "Frank", "Grace", "David", "Hannah", "Liam", "Mia"]
waitlist = []
print("\n\nStage 1")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 2
waitlist.extend(["Ken", "Jack", "Ivy"])
print("\n\nStage 2")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 3
waitlist.append("Noah") 
waitlist.append("Oliver") 
print("\n\nStage 3")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 4
confirmed_guests.remove("Alice")
print("\n\nStage 4")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 5
is_charlie_included = "Charlie" in confirmed_guests
print(f"It is {is_charlie_included} that Charlie is in the guest list")
print("\n\nStage 5")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 6
confirmed_guests.remove("David")
confirmed_guests.remove("Eve")
print("\n\nStage 6")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 7
confirmed_guests.extend(waitlist[0:2]) #using pop confirmed_guests.extend([waitlist.pop(0), waitlist.pop(0)])
waitlist = waitlist[2:] # this would not be needed using pop()
print("\n\nStage 7")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 8
waitlist.pop()
print("\n\nStage 8")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 9
print(f"The last three guest on the list are => {confirmed_guests[-3:]}")
print("\n\nStage 9")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 10
confirmed_guests.append(waitlist[-1])
waitlist.pop()
print("\n\nStage 10")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 11
print(f"The number of guest that'll be attending the wedding is => {len(confirmed_guests)}")
print("\n\nStage 11")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 12
confirmed_guests.sort()
print(f"The names of guest attending the wedding in an alphabetical order {confirmed_guests}")
print("\n\nStage 12")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 13
confirmed_guests.append("Collins")
confirmed_guests.remove("Grace")
confirmed_guests.remove("Noah")
confirmed_guests.sort()
print("\n\nStage 13")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 14
guests_list_for_caterer = confirmed_guests.copy()
print(f"The guest list for the caterer => {guests_list_for_caterer}")
print("\n\nStage 14")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)

# Stage 15
waitlist.clear()
print("\n\nStage 15")
print("Confirmed guests: ", confirmed_guests)
print("Waitlist: ", waitlist)