# I am a comment 
# print ("Hello, World!")

# cmd + /

first_name = "Mohamed" # String, str()
last_name = "Morsy"

print(first_name)
print(type(last_name))  # type is showing the data type of the variable

x = 100     #Integer, int()
y = 12.54   # Float, float()

# print(x)
# print(type(x))

# print(y)
# print(type(y))

# print(100 + y - x)
# print("x" + first_name)   # Concatenation, Concat

# print(0.1 + 0.2)

# print(x * 3)

# print((100 + 20) * 5)

print(9 / 4)     # always return float
print(9 // 4)   # floor division
print(9 % 4)    #modulus, division remainder

print(12 ** 2)  # Power, exponentatiation highest priority

print(144 ** 0.5)  # square roots

print(first_name + " Smith")
print("=" * 100)

condition = True   # Boolean, bool() (True or False)

CONDITION = False

print(condition)
print(CONDITION)

nothing = None   # NoneType

# print(print("Hello"))  that will always return None
number = 100

print("Hello" + str(number))

x = "1000"
y = "100.000"
# print()

number = str(number)

print(type(number))

print(100 + int(x))

print(100 + float(y))

print(int(True), float(False))



name = "Jack"
name1 = ""      #Only string with no input will be false # zero is the INT to return false same like None and 0.0 for float will return false
print(bool(name))
print(bool(name1))

side_b = float(input("Enter side B: "))
side_a = float(input("Enter side A: "))
side_c = float(input("Enter side C: "))

sp = (side_a + side_b + side_c) / 2

area = (sp * (sp - side_a) * (sp - side_b) * (sp - side_c)) ** 0.5

print("The area of triangle is " + str(area) + "mm^2")