# Task 1
names = ['Sarah', 'Jessica', 'Anthony', 'Jack', 'Simon', 'Arthur', 'Maria', 'Samantha']

long_names = []
short_names = []

for name in names:
    if len(name) > 5:
        long_names.append(name)
    else:
        short_names.append(name)    

print(long_names)
print(short_names)

#Task 2
years_list = [2012, 2011, 1492, 1861, 1600, 1700, 1800, 1900, 2000]

for year in years_list:
    if year % 4 == 0:
        print("Yes")
    else:
        print("No")

#Task 3

people = [
    ('Jane', 'Smith', 26, 'Female'),
    ('Jack', 'Green', 30, 'male'),
    ('Maria', 'Gold', 29, 'female'),
    ('Simon', 'Bloom', 35, 'Male'),
]

for person in people:
    if person[3].lower() == "male":
        print("This is ",person[0],person[1], "He is ",person[2],"years old")
    else:
        print("This is ",person[0],person[1], "She is ",person[2],"years old")

#Task 4
students = [
    {
        "name": "Jack",
        "surname": "Smith",
        "courses": [
            "Math",
            "Physics",
            "Chemistry",
        ],
    },
    {
        "name": "Sarah",
        "surname": "Brown",
        "courses": [
            "Art",
            "Spanish",
            "Geography",
        ],
    },
    {
        "name": "Maria",
        "surname": "Gold",
        "courses": [
            "English",
            "Literature",
            "History",
        ],
    },
]

for student in students:
    courses = " ".join(student["courses"])
    print("Student name",student["name"], student["surname"],",student courses:",courses)