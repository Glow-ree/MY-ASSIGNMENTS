# Set of all students in the class
all_students = {
    "Susan", "Great", "Charles", "David", "Emmanuel",
    "Prince", "Grace", "Henry", "Mary", "Evans"
}

# Attendance records
monday = {"Susan", "Great", "Charles", "David", "Emmanuel", "Prince"}
tuesday = {"Susan", "Charles", "Emmanuel", "Grace", "Henry", "Mary"}
wednesday = {"Susan", "Great", "Emmanuel", "Grace", "Mary", "Evans"}

# Students who attended all 3 days
all_three_days = set()

for student in all_students:
    if student in monday:
        if student in tuesday:
            if student in wednesday:
                all_three_days.add(student)

# Students who missed at least one day
missed_at_least_one = set()

for student in all_students:
    if student not in all_three_days:
        missed_at_least_one.add(student)

# Students who attended only once
only_once = set()

for student in all_students:
    count = 0

    if student in monday:
        count = count + 1

    if student in tuesday:
        count = count + 1

    if student in wednesday:
        count = count + 1

    if count == 1:
        only_once.add(student)

# Students who attended at least one day
attended_any_day = set()

for student in monday:
    attended_any_day.add(student)

for student in tuesday:
    attended_any_day.add(student)

for student in wednesday:
    attended_any_day.add(student)

# Students who never attended
never_attended = set()

for student in all_students:
    if student not in attended_any_day:
        never_attended.add(student)

# Display results
print("ALL STUDENTS")
for student in all_students:
    print(student)

print("\nSTUDENTS WHO ATTENDED ALL 3 DAYS")
for student in all_three_days:
    print(student)

print("\nSTUDENTS WHO MISSED AT LEAST ONE DAY")
for student in missed_at_least_one:
    print(student)

print("\nSTUDENTS WHO ATTENDED ONLY ONCE")
for student in only_once:
    print(student)

print("\nSTUDENTS WHO NEVER ATTENDED")
for student in never_attended:
    print(student)