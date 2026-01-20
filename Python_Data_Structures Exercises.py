### Problem 1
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