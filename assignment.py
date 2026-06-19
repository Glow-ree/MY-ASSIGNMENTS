#Exercise 3 - Your street as a data structure
#Topics: Lists, Tuples, Sets, Loops.

# List of tuples: (building name, type, year built)

buildings = [
    ("Boniface House", "Estate", 2012),
    ("Ahia Nkwoukwu", "Market", 2005),
    ("Magaret High", "School", 1998),
    ("Federal Medical Center", "Hospital", 1985),
    ("Dunamis International", "Church", 1975),
    ("Crunchies", "Restaurant", 2008),
    ("National Library", "Educational", 1992),
    ("Shoprite", "Mall", 2018)
]

current_year = 2026

# Variables for oldest building
oldest_name = buildings[0][0]
oldest_type = buildings[0][1]
oldest_year = buildings[0][2]

# Store unique building types manually
unique_types_list = []

# Variables for average age
total_age = 0
building_count = 0

print("STREET BUILDING REPORT")

print("")
print("ALL BUILDINGS")

print("")
print(f"{'Building':25} {'Type':15} {'Year Built'}")

for building in buildings:

    name = building[0]
    building_type = building[1]
    year_built = building[2]

    print(f"{name:25} {building_type:15} {year_built}")

    # Count buildings manually
    building_count = building_count + 1

    # Calculate age
    age = current_year - year_built
    total_age = total_age + age

    # Find oldest building
    if year_built < oldest_year:
        oldest_year = year_built
        oldest_name = name
        oldest_type = building_type

    # Manually check if building type already exists
    found = False

    for item in unique_types_list:
        if item == building_type:
            found = True

    if found == False:
        unique_types_list = unique_types_list + [building_type]

# Convert list to set
unique_types = set(unique_types_list)

print("")
print("OLDEST BUILDING")
print(f"{oldest_name:25} {oldest_type:15} {oldest_year}")

print("")
print("UNIQUE BUILDING TYPES")
for item in unique_types:
    print(item)

print("")
print("BUILDINGS BUILT AFTER 2000")

for building in buildings:

    name = building[0]
    building_type = building[1]
    year_built = building[2]

    if year_built > 2000:
        print(f"{name:25} {building_type:15} {year_built}")

average_age = total_age / building_count

print("")
print("AVERAGE AGE OF BUILDINGS")
print(average_age, "years")