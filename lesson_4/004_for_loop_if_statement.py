from pprint import pp

# empty = {}
# empty = dict()

# print(type(empty))

# person = {
#     "name": "Jack",
#     123: "int_key",
#     0.23: "float_key",
#     (1, 2): "tuple_key"
# }

# person = {
#     "name": "Jack",
#     "age": 37,
#     "courses": [
#         "Math",
#         "Art",
#         "Physics",
#     ],
#     "info":{
#         "height": 176,
#         "weight": 85,
#     },
#     "name": "Bob",
# }

# print(person["courses"][1].upper())
# print(person["courses"][1].lower())
# print(person["info"]["weight"])
# person["name"] = "Mohamed"
# person["phone"] = "55-555-555"


# # pp(person["school"])
# print(person.get("name"))
# print("name" in person)     #check keys not values
# person.update(phone = "556-6666", car_make="Honda")
# person.update({"phone": "474848", "car_make": "Honda"})

# deleted = person.pop("name")
# deleted = person.popitem()
# print(deleted)
# del person
# del person["name"]

# print(len(person))
# print(list(person))
# print(person.keys())
# print(person.values())
# print(person.items())
# # pp(person)
# # x = [1,2,3,4]
# x = [("name","Jack"),("surname","Smith")]
# print(dict(x))
# id = input("Enter Estonian ID code: ")

# if id.isdecimal():
#     if len(id) == 11:
#         print("all good")
#     elif len(id) < 11:
#         print("too short")
#     else: print ("too long")
# else:
#     print("ID must be all numbers")


# idcode_check = []
# message = ""
# if id.isdecimal():
#     idcode_check.append(True)
# else:
#     message += "ID code must contain numbers only. \n"
#     idcode_check.append("False")

# if len(id) > 11:
#     message += "too long. \n"
#     idcode_check.append(False)
# elif len(id) < 11:
#     message += "too short. \n"
#     idcode_check.append(False)
# else:
#     idcode_check.append(True)

# if all(idcode_check):
#     print("all good")
# else:
#     print(message)

# names = ["Jack", "Marry", "Sarah"]

# if "Jack" not in names:
#     names.append("Jack")

# if "Bob" in names:
#     names.remove("Bob")

# x = 0
# while x < 10:
#     print("I take", x)
#     x += 1

# for letter in "python":
#     if letter == "t":
#         continue
#     if letter == "o":
#         break
#     print(letter)

# while True:
#     id = input("enter id: ")

#     if id.isdecimal():
#         if len(id) == 11:
#             print(id)
#             while True:
#                 user_choice = input("1.show ID\n" \
#                                     "2.Tell date of birth\n" \
#                                     "3.Change ID\n" \
#                                     "0.Exit\n" \
#                                     "-->")      
#                 if user_choice == '1':
#                     print("ID", id)
#                 elif user_choice == '2':
#                     print(f"{id[5:7]}.{id[3:5]}.{id[1:3]}")
#         else:
#             print("try again")
#             continue
#     else:
#         print("try again")
#         continue


# print(f"your ID is {id}!")
 
# try:
#     100 / 0
# except:
#     print("some error")

# square_width = input("Enter width of a square: ")

# try:
#     square_width = float(square_width)
# except:
#     print("Square width must be a float or int.")
# else:
#     print("Area:",square_width ** 2)

# id = input("enter id: ")

# try:
#     int(id)
#     if len(id) != 11:
#         raise UserWarning
# except ValueError:
#     print("code you enter is not a numeric")
# except UserWarning:
#     print("Short code")
# else:
#     print(id, "is correct")
# finally:
#     print("Good bye")

