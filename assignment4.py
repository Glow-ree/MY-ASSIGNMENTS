# Exercise 4 - PHONE CONTACT DEDUPLICATOR
# Topics: Lists, Sets, Strings, Loops

contacts = [
    "Solomon Deborah",
    "Mercy Eze",
    "John Peace",
    "Monday Anita",
    "Anya Favour",
    "Nwachukwu Victoria",
    "Okezie Evans",
    "Boniface Victor",
    "Julliet Agu",
    "Blessing Udo",
    "solomon deborah",
    "Mercy Eze ",
    " JOHN PEACE",
    "monday anita ",
    "ANYA FAVOUR"
]

print("ORIGINAL CONTACT LIST")

for contact in contacts:
    print(contact)

# Store cleaned contacts
cleaned_contacts = []

# Store duplicates
duplicates = set()

# Store unique contacts
unique_contacts = set()

# Process each contact
for contact in contacts:

    # STEP 1: Remove leading and trailing spaces

    start = 0
    end = len(contact) - 1

    while start < len(contact) and contact[start] == " ":
        start += 1

    while end >= 0 and contact[end] == " ":
        end -= 1

    cleaned = ""

    for i in range(start, end + 1):
        cleaned += contact[i]

    # STEP 2: Convert all letters to lowercase

    lower_name = ""

    for ch in cleaned:
        lower_name += ch.lower()

    # STEP 3: Capitalize first letter of each word

    final_name = ""
    new_word = True

    for ch in lower_name:

        if new_word and ch != " ":
            final_name += ch.upper()
            new_word = False

        else:
            final_name += ch

        if ch == " ":
            new_word = True

    # STEP 4: Detect duplicates

    if final_name in unique_contacts:
        duplicates.add(final_name)

    else:
        unique_contacts.add(final_name)
        cleaned_contacts.append(final_name)

# STEP 5: Sort alphabetically using Bubble Sort

n = len(cleaned_contacts)

for i in range(n):
    for j in range(0, n - i - 1):

        if cleaned_contacts[j] > cleaned_contacts[j + 1]:

            temp = cleaned_contacts[j]
            cleaned_contacts[j] = cleaned_contacts[j + 1]
            cleaned_contacts[j + 1] = temp

# Display cleaned list

print("\n")
print("CLEANED CONTACT LIST")

number = 1

for contact in cleaned_contacts:
    print(number, "-", contact)
    number += 1

# Display duplicate report

print("\n")
print("DUPLICATE REPORT")

if len(duplicates) == 0:
    print("No duplicates found")

else:
    for name in duplicates:
        print("Duplicate:", name)

# Summary

print("")
print("SUMMARY")
print("Original Contacts :", len(contacts))
print("Unique Contacts   :", len(cleaned_contacts))
print("Duplicates Found  :", len(duplicates))