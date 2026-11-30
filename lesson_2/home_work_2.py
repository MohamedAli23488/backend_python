#TASK 1: The Receipt Formatter

raw_item_name = "   coffee mug  "
price = 12.5
quantity = 3

cleaned_name = raw_item_name.strip()

total_cost = price * quantity

print(f"You bought 3 {cleaned_name}(s) for a total of ${total_cost}.")

#TASK 2: Username Generator

first_name = "Alice"
last_name = "Smith"
birth_year = "2004"

first_name_first_3_letter = first_name[:3]
last_name_first_3_letter = last_name[:3]
birth_year_last_2_digits = birth_year[:-2]
print((first_name_first_3_letter + last_name_first_3_letter+ birth_year_last_2_digits).lower())

#TASK 3: Loud or Quiet?

sentence = "I am learning PYTHON right now!"

if sentence.isupper():
    print("Sentence is completely True")
else:
    print("Sentence is completely False")

if sentence.endswith("!"):
    print("Sentence ending with exclamation mark \"!\"")
else:
    print("Sentence not ending with exclamation mark \"!\"")

if sentence.find("python") != -1:
    print("Sentence contains python in it")
else:
    print("Sentence doesn't contain python in it")

#TASK 4: Simple Password Validator

password = "Password123"

if len(password) >= 8:
    if password == "Password123":
        print("Password accepted")
    else:
        print("Wrong password")
else:
    print("password is less than 8 characters")

#TASK 5: Even, Odd, or Decimal?

raw_number = "42"

if raw_number.find(".") != -1:
    print(float(raw_number))
elif int(raw_number)% 2 == 1:
    print("raw_number is odd")
else: 
    print("raw_number is even")

#TASK 6: Email Domain Checker

email = "alex.chen@university.edu"

if email.find("@") != -1:
    if email.find(".") != -1:  # was always ignored while testing the code and after checking the syntax the last else was linked to the first IF 
        if email.endswith(".edu"):
            print("Student/Academic account")
        elif email.endswith(".gov"):
            print("Goverment account")
        else:
            print("Standard account")
    else:
        print("Invalid email format")

#TASK 7: Temperature Converter

temp_value = 25.0
unit = " c "

cleaned_unit = unit.strip().lower()

if cleaned_unit == "c":
    print(f"Temperture in Fahrenheit is {((temp_value * 9/5) + 32):.1f}f")
elif cleaned_unit == "f":
    print(f"Temperture in Celsius is {((temp_value -32) * 5/9):.1f}f")
else:
    print("Invalid unit entered")