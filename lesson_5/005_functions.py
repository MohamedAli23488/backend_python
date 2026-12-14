# def say_hello(name, surname):
#     print(f"Hello {name} {surname}!")

# say_hello("Mohamed","Morsy")

# def rectangle_area(width,height):
#     return width * height

# area = rectangle_area(10,20)
# print(area)

# def say_hello(name ="", surname=""):
#     if name and surname:
#         print(f"Hello {name} {surname}!")
#     else:
#         print("Hello stranger")

# say_hello("Mohamed","Morsy")
# say_hello()

# def odd_or_even (number):
#     if number % 2 == 0:
#         return "Even"
#     return "Odd"

# print(f"100 is an {odd_or_even(11)} number")

# def is_eve (number):
#     if number % 2 == 0:
#         return True
#     return False

# x = 101

# if is_eve(x):
#     print("is even")
# else:
#     print("is odd")

# order = {"width": 100,"height":200,"quantity":45,}

# def area(order):
#     return width * height 

# def materials(order):
#     return area(order.get("width"),order.get("height")) * order.get("quantiy")

# def sample(a, b=0,*args):
#     print(a)
#     print(b)
#     print(args)

# sample(10, 20, 1,2,4,4)

# def sample(a,*args,b=0,**kwargs):
#     print(a)
#     print(b)
#     print(args)
#     print(kwargs)

# sample(200,1,2,4,5,6,7,8,9,10,20,b=30,name="MOH",surname="Mor")

# def say_hello(name):
#     print("Hello" + name)

# say_hello()

# print("hello", "world", sep=123)

# def sample(
#         name: str,
#         price: int | float,
#         scores: list[int | float],
#         info: dict[str, str],
#         age: int = 0,
#         ) -> bool:
#     print("STR", name)
#     print("number", price)
#     print("list", scores)
#     print("dict", info)
#     print("optional", age)
#     return True

# sample("Jack",
#        1000.2,
#        ["Art","Geo"],
#        {"eye_color","Brown"},
#        35
# )

# from typing import Any

# def sample(value: Any):
#     print(value)
# sample("asdj")

# a,b,c = 10,20,30

# def sample():
#     a,b,c = 1,2,3
#     print("local * a:",a,"b",b,"c",c)
# sample()
# print("Global * a:",a,"b:",b,"c:",c)

# def wrapper(fn: function):
#     print("starting...")
#     fn()
#     print("ending...")

# def say_hello():
#     print("Hello world")

# wrapper(say_hello)