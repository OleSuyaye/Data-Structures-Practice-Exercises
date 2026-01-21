### Problem 1: Student Scores (List ➜ Set ➜ Dictionary)
scores = [90, 85, 90, 78, 85, 92]

# Remove duplicate scores
# Sort the unique scores highest to lowest
# Assign each score a rank (1 = highest)
# Store the result as a dictionary

# Remove duplicate scores
unique_scores = set(scores)
print(unique_scores)

# Sort the unique scores highest to lowest
sorted_unique_scores = sorted(unique_scores)
print(sorted_unique_scores)
highest_to_lowest = sorted(sorted_unique_scores, reverse= True)
print(f" The ranking of highest_to_lowest is: {highest_to_lowest}")

# Assign each score a rank (1 = highest) and store the result as a dictionary
rank_list = []
for i in range(1, len(highest_to_lowest)+1):
    rank_list.append(i)
print(rank_list)
ranked_scores = dict(zip(highest_to_lowest,rank_list))
print(ranked_scores)

### Problem 2: User Registration System (List vs Set)
registrations = ["kev", "katie", "kev", "wanja", "katie"]
# Tasks
# Store only unique users
# Check if "randy" is registered
# Add "randy" if not already present

# Store only unique users
unique_users = set(registrations)
print(unique_users)

# Check if "randy" is registered
if "randy" not in unique_users:
    print("User Randy is not present in registrations")
else:
    print("User Randy is present in registrations.")

# Add "randy" if not already present
unique_users.add("randy")
print(unique_users)

### Problem 3: Fixed Location Data (Tuple)
nairobi = (1.2921, 36.8219)
# Access latitude and longitude safely
print(nairobi[0])
print(nairobi[1])
# Unpack the tuple into variables

nairobi_latitude, nairobi_longitude = nairobi
print(nairobi_latitude)
print(nairobi_longitude)

### Problem 4: Product Inventory (Dictionary)
inventory = {
    "apples": 10,
    "bananas": 5,
    "oranges": 8
}

# Tasks
# Increase bananas by 3
# Add "mangoes" with quantity 6
# Remove "oranges"

#Increase bananas by 3
inventory["bananas"] = inventory["bananas"] +3 
print(inventory)

# Add "mangoes" with quantity 6
inventory["mangoes"] = 6
print(inventory)

# Remove "oranges"
inventory.pop("oranges")
print(inventory)
