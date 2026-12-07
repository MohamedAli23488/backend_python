# Task 1 
nums = [10, 20, 30, 40, 50]

first_elemnt = nums[0]
last_elemnt = nums[-1]
print("first element is " + str(first_elemnt))
print("lasr element is " + str(last_elemnt))

new_list = nums[1:4]
print("The new list = " + str(new_list))

#Task 2

a = [1, 2, 3]
b = [4, 5]

a.extend(b)
print(a * 3)

#Task 3

colors = ["red", "green", "blue"]

colors.remove("green")
colors.insert(1,"yellow")
colors.append("purple")
print(colors)


#Task 4
t = ("apple", "banana", "cherry", "date", "kiwi")
print(t[0:3])
print(t[2:-1])


#Task 5
coords = (10, 20, 30)

coords = list(coords)
x = coords.pop(0)
y = coords.pop(0)
z = coords.pop(0)
print(x,y,z)


#Task 6
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}

print(s1 & s2)
print(s1 - s2)

#Task 7
items = [1, 2, 2, 3, 4, 4, 4, 5]

items_set = set(items)
items = list(items_set)
print(items)


#Task 8
x = {1, 2, 3, 4}
y = {3, 4, 5, 6}

print(x ^ y)

#Task 9
word = "mississippi"

word_set = set(word)
word_list = list(word_set)
number_of_characters = len(word_list)
print(number_of_characters)


#Task 10
a = {1, 2}
b = {1, 2, 3, 4}

print(a <= b)
print(b >= a)

#Task 11
animals = {"cat", "dog", "bird", "fish"}

animals.discard("bird")
animals.discard("turtle")
print(animals)

#Task 12
list_of_sets = [{1, 2}, {2, 3, 4}, {4, 5}]

set1 = list_of_sets[0]
set2 = list_of_sets[1]
set3 = list_of_sets[2]
new_set = set1.union(set2.union(set3))
print(new_set)

#Task 13
numbers = [12, 7, 34, 23, 45, 66, 89, 90, 102]

for num in numbers:
    if num % 2 == 0:
        print(num)


#Task 14
words = ["Apple", "banana", "kiwi", "Avocado", "cherry", "apricot", "pear"]

for word in words:
    if len(word) > 5:
        print(word)


#Task 15
temperatures = [15, -3, 0, 22, -8, 11, -1, 4, -10]

positive_list = []
negative_list = []

for temp in temperatures:
    if temp > 0:
        positive_list.append(temp)
    else:
        negative_list.append(temp)
        
print(positive_list,negative_list)



# #Task 16
# scores = [95, 82, 67, 91, 74, 88, 59, 100]

# for score in scores:
#     if score > 90:
#         print ("A")
#     elif score <= 89:
#         print("B")
#     elif score <= 70:
#         print("B")
#     else:
#         print("c")


#Task 17
data = [10, -5, 25, 40, -12, 85, 105, 30, -2]

positive_list = []

for num in data:
    if num > 0:
        positive_list.append(num)

print(sum(positive_list))


#Task 18
mixed_items = [10, "apple", 25, "banana", 42, "cherry", 99]

int_list = []
str_list = []

for item in mixed_items:
    if type(item) == int:
        int_list.append(item)
    else:
        str_list.append(item)

print(int_list)
print(str_list)