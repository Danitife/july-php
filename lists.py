means_of_transportation = ["Plane", "Ship", "Car", "Train"]
print(means_of_transportation)
means_of_transportation.append("Camel")
print("Added camel", means_of_transportation)

means_of_transportation.remove("Car")
print("Removed Car", means_of_transportation)

means_of_transportation.insert(0, "Lorry")
print("Inserted Lorry", means_of_transportation)

has_helicopter = "Helicopter" in means_of_transportation
print(f"It is {has_helicopter} that helicopter is in the list")

means_of_transportation[0] = "Aeroplane"
print("Changed plane to aeroplane", means_of_transportation)

first_three = means_of_transportation[0:3]
print(f"The first three means of transportation are {first_three}")

print(f"The last means of transportation on the list is {means_of_transportation[-1]}")
