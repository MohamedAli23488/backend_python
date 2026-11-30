string_sample1 = "Hello world world"
string_sample2 = "fiRst LettEr Is LOWErCase"
string_sample3 = "  ** !   extra whitespace string    ** ! "
string_sample4 = "der fluß"

#print(string_sample1)

"""" 

Multi line comment

"""

#escape -> ' " \

text = "My favourite \\book \nis \"Metro 2033\""    # \n stands for linebreak

print(len(string_sample1)) #return integer the index of the character

print(string_sample1[1])

#print(string_sample1[17])

print(string_sample1[-1])

#[Start : End] for slice the string
print(string_sample1[6:10])     #last index is always not included

print(string_sample1[-10:-1])   #it always start from left to right 

print(string_sample1[-10:])

print(string_sample1[6:])

print(string_sample1[:5])

#[start:end:step]

print(string_sample1[::2])

print(string_sample1[::-2])

#string_sample1 = string_sample1[:5]

print(string_sample2.upper())

print(string_sample4.lower())

print(string_sample4.casefold())    #casefold is changing the special letter to lower latin the danger of it that it change the length of the strings

print(string_sample2.title())

print(string_sample2.capitalize())

print(string_sample3.strip(" *!"))   

print(string_sample3.lstrip(" *!"))

print(string_sample3.rstrip(" *!"))

print(string_sample1.replace("world","planet"))

print(string_sample1.replace(" ",""))

print(string_sample1.replace("world","planet", 1))

print(string_sample1.find("world")) #return string and it only find first match

print(string_sample1.count("world"))

print(string_sample1.replace("world","planet").upper())


a = "Hello"
b = "World"

#print(a + " " + b)

# print(a, b, 123, True, sep="\n", end="")
# print(a)

# name = "Jack"
# salary = 2000

# emp_str = "Hello {0}. Your salary is {1}$. {1}"
# print(emp_str.format(name, salary))

product = "computer"
price = 1000

text = "This {pro} costs {prc:.2f}$."
print(text.format(pro=product, prc=price))

name = "Jack"
salary = 1000

print(f"This is {name}. His salary is {salary:.2f}$.")

x = 0

if x > 0: 
    print("X is greater is than 0")
elif x == 0 :
    print("X is 0")

else: 
    print ("X is smaller than 0")
    print("Good bye")
