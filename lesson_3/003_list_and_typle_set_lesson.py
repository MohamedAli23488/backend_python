# empty = []
# empty =list ()

# print(type(empty))
# print(bool(empty))

# filled_list = [123, 12.32, "Hello world",[1,2,[10,200,300],3,4,5],True,None]

# print(len(filled_list))
# print(filled_list[0])
# print(filled_list[3])
# print(filled_list[-1])
# print(filled_list[3][2])
# print(filled_list[3][2][1])
# print(filled_list[2:5])     # every time you add : will get a list as we are slicing the list

# courses = ["Art", "Geography", "Chemistry", "Math", "Math", "Math"]
# courses = ["Art", "Geography", "Chemistry", "Math"]

# print(id(courses))

# courses[0] = "Physics"

# print(courses)
# print(id(courses))
# courses.append("Physics")        #add to the very end of the list
# courses.insert(1, "programming") #add to a specific place 
# courses.extend("Physics")          #add each character to end of the list 
# courses.extend(["Physics"])        # add the item to the end of the list
# courses.extend(["Physics", "Programming"])        # add each item to the end of the list - take each element and deal with it as append
# courses.remove("Math")             # remove the element from the list- it will remove the first element match in case of repeating elements
# courses.pop()                      # remove the last elemnt from the list and it can return the element value
# delete = courses.pop()             # it can delete index by mention the index inside the brackets pop(0)
#print(delete)

# courses.reverse()
# courses.sort()          #ascendingly
# courses.sort(reverse=True)          #descendigly
# print(sorted(courses))
# print(min(courses))
# print(max(courses))
# print(sum([1,2,3,4,5,6]))

# print(courses.count("Math"))
# print(courses.index("Math"))
# print(courses)

# courses_str = ", ".join(courses)
# print(courses_str)

# text = "Hello people of planet Earth. How are you?"
# print(text.split(" "))
# print(text.replace(".","").replace("?","").lower().split(" "))

# print([1,2,3]+[4,5])

# tuples ---> is not changable
# empty = ()
# empty = tuple()
# empty = (1,)

# print(type(empty))

# courses = ("Art", "Geography", "Chemistry", "Math")

# courses = list(courses)
# courses[0] = "literatue"
# courses = tuple(courses)
# print(courses[1:4])
# print(courses)

#sets

# empty = set()
# print(type(empty))

# courses = {"Art", "Geography", "Chemistry", "Math"}
# courses.add("physics")
# courses.update("physics")
# courses.update({"algebra"})
# courses.remove("Math")
# delete = courses.pop() #can not have index inside as there is no order in the set

# set1 = {"Math","Programminng","Physics","Geography"}
# set2 = {"Math","English","Estonian","Physics"}

# print(set1.difference(set2))
# print(set2.difference(set1))
# set1.difference_update(set2)
# print(set1 - set2)
# set1 -= set2
# print(set1)

# print(set1.intersection(set2))
# print(set1 & set2)

# print(set1.symmetric_difference(set2))
# print(set1 ^ set2)

# print({"Art","Geography"}.issubset(courses))
# print({"Art","Geography"}<=(courses))

# print(courses.issuperset({"Art", "Geography"}))
# print(courses>=({"Art", "Geography"}))

for num in range(10):
    print(num)

print("Bye")
