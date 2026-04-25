details = ("FirstName", "LastName", 14, 160, 50, "FavouriteSubject")
details_list = list(details)
print(details_list)

# Tuple with personal details (example data)
personal_details = ("Alex", "Smith", 15, 162, 50, "Math")

# Empty list to store the converted values
details_list = []

# Loop through the tuple and append each item into the list
for item in personal_details:
    details_list.append(item)

# Show the result
print(details_list)