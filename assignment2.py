# Input data
full_name = "Boniface Glory Chihurumnanya"
mother_name = "Boniface Goodness Uzoma"
street = "Umudinkwa Ubakala"

# Combine strings
combined = full_name + mother_name + street

# Remove spaces manually and convert uppercase letters to lowercase
text = ""

for character in combined:
    if character != " ":
        text = text + character.lower()

# Total characters
total_characters = 0
for character in text:
    total_characters = total_characters + 1

# Unique letters
unique_letters = set()

for character in text:
    unique_letters.add(character)

# Count vowels
vowel_count = 0

for character in text:
    if character == "a" or character == "e" or character == "i" or character == "o" or character == "u":
        vowel_count = vowel_count + 1

vowel_percentage = (vowel_count / total_characters) * 100

# Find most repeated letter
highest_count = 0
most_repeated = ""

for letter in unique_letters:
    count = 0

    for character in text:
        if character == letter:
            count = count + 1

    if count > highest_count:
        highest_count = count
        most_repeated = letter

# Check for all 5 vowels
has_a = False
has_e = False
has_i = False
has_o = False
has_u = False

for character in text:
    if character == "a":
        has_a = True
    elif character == "e":
        has_e = True
    elif character == "i":
        has_i = True
    elif character == "o":
        has_o = True
    elif character == "u":
        has_u = True

all_vowels = has_a and has_e and has_i and has_o and has_u

# Output
print("Combined String:", combined)
print("Total Characters (no spaces):", total_characters)
print("Unique Letters:", unique_letters)
print("Vowel Percentage:", vowel_percentage)
print("Most Repeated Letter:", most_repeated)
print("Occurrences:", highest_count)
print("Contains All 5 Vowels:", all_vowels)