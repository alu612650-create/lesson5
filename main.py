# lesson5
from os import name

# інтроспекція модулі та класів


# Інтроспекція - досліджуємо код самостійно

import requests
#
# #import requests
# # print(requests.__version__)
#
#
# #print(type(5))   # дозволяє дізнатися тип даних якогось обєкта
# list=[]
# for method in dir(list):
#  #   print(method)
# #str1 = "text"
# #print(hasattr(list,"reverse")) # перевіряє чи є в обєкта функція або атрибут
# #print(getattr(str1,"reverese","Error")) # дозволяє отримати атрибути (функцію)
#
#
# #def first():
# #    pass
# #print(callable(first))
#
# class First:
#     pass
#
# class Second(First):
#     pass
#
# #print(issubclass(First,Second))
# #print(issubclass(Second,First))
#
# # first = First()
# # #print(issubclass(first,Second))
# #
# import inspect
# #
#
# class Human:
#     def __init__(self, age, height, name="John"):
#         self.age = age
#         self.name = name
#         self.secondname = "Wich"
#
# print(inspect.ismodule(requests))  #перевіряє чи обєкт модулем (бібліотекою)
# print(inspect.isclass(Human))
# print(inspect.isfunction(first))
# print(inspect.getmodule(requests.get))
# print(inspect.getmodule(list))
#
# sig = inspect.signature(Human)
#
# for param in sig.parameters. values():
#     print(param.name, param. default)



# lesson6
# винятки генерація та оброблення винятків

# BaseException
# NameError
# TabError
# SyntaxError

#Задача 1. перевірити за допомогою try,except код (в блоці except вивести повідомлення про помилку)
# if 4>8
#     print("4>8")
# else:
#     print("8>4")


#
# try:
#     if 4 > 8:
#         print("4 > 8")
#     else:
#         print("8 > 4")
# except Exception as e:
#     print("Сталася помилка:", e)


#
# try:
#     print("Hello")
#     try:
#         print(4/0)
#     except:
#         print("Error 1")
# except:
#         print("Error 2")


# try: # пише код який перевіряємо
#    print(2+"2")
# except: # пише код який спррацює якщо помилка є
#     print("error")
# else: # пише код який спрацює якщо помилки не має
#     print("no problem")
# finally:  # пише код який спрацює в будь якому випадку
#     print(5+5)


# try:
#     print(name1)
# except NameError as error: # витягуємо текст помилки
#      print(error)
# except Exception as e:
#     print(e)

# def second(a,b):
#     if type(a)!=int:
#         raise TypeError(f"Sorry, we can't work with {type(a)}. We need int")
#     else:
#         return a+b
#
# a="asdd"
# b=5
# second(a,b)



# створення винятків

class BildsngError
    def __str__(self):
        return "не вистачає матеріалів"

def check_mat(a,limit):
    if a>limit:
        return "достатньо"
    else:
        raise BildsngError(a)

material=123
