import json
from turtle import right
import pandas as pd
import numpy as np
import gc
n = input("wrine number");
#list
my_List = [1, 2, 3]
my_List.append(n)
#tuple
my_tuple = (1, 2, 3)
#dict
my_dict = {"name": "Alice", "age": 25, "city": "Neapoly"}
print(my_dict["name"]) # Alice
#SET is the list where we have unic elements
my_set = {1, 2, 3, 1, 2}
print(my_set) # {1, 2, 3}
# operations --> " | " its association, " & " its intersection, " - " its diference
# DIFERENCE BETWEEN " == " AND " is " and what is operator "in"
# we use "in" when we want to check are we have this element
list1 = [1,2,3]
list2 = [1,2,3]
list3 = list1

print(list1 == 2) #True becouse they have same numbers
print(list1 is list2) #False becouse thay are diferent objects in Memory
print(list1 is list3) # True - its same objects

# Comprehensions
squeres = []
for x in range(5):
    squeres.append(x**2)

# Comprehensions with List
squeres = [x**2 for x in range(5)] #there we cna add IF
print(squeres)
# Comperehensions with Dict
squeres_dict = {x: x**2 for x in range(5)}
# Comprehension with Set
unique_squares = {x**2 for x in [1, 2, 2, 3, 3]}

def example_function(a, b, *args, **kwargs):
    print(f"a: {a}, b: {b}")
    print(f"args: {args}")
    print(f"kwargs: {kwargs}")

example_function(1, 2, 3, 4, 5, name="Alice", age = 25)

#Lambda function

#standart
def squere(x):
    return x**2

#lambda
square = lambda x: x**2


# Decorator 
def my_decorator(func):
    def wrapper():
        print("Somethings happen")
        func()
        print("somethings happen")
    return wrapper

@my_decorator
def say_hello():
    print("Hello")

say_hello()





# Split and Join comand for separate or join words in line
#split
text = "Hello world from Python"
words = text.split()
#join
words = ['Hello','world', 'from', 'Python']
text = " ".join(words)

# read, write, append, of files and how write it
# r - is ream
# w - is write (rewriting)
# a - append (adding in end)
# r+ - read and write
with open('file.txt', 'r') as file:
    content = file.read()
    print(content)
# if you write strip() thay will remove all spacees in lane

#data membering files, and writing in JSON
data = {
    "name": "Alice",
    "age": 25,
    "cities": ["New York", "London", "Tokyo"]

}

with open('data.json', 'w' ) as file:
    json.dump(data, file, indent=4) #indent is for beutifull formatin

with open('data.json', 'r') as file:
    loaded_data = json.load(file)
    print(loaded_data["nama"]) #Alice

#convertation in json and in string
json_string = json.dump(data) # dict -> string
python_dict = json.loads(json_string) # string -> dict


# encoding
with open('file', 'r', encoding='utf-8') as file:
    content = file.read()

# PANDAS
# series - massiv with 1d with index
# DataFrame - matrix type table like Exel

#Series
s = pd.Series([1, 3, 5, np.nan, 6, 8])
print(s)

#DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Alex'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Yerevan', 'Moscow']
}
df = pd.DataFrame(data)
print(df)
# Get row and column of DataFrame (u can get it with df.Name to but its whe you dont have space)
#col
ages = df['Age']
subset = df[['Name', 'City']]
#row
first_row = df.iloc[0]
first_two_rows = df.iloc[0:2] #next 2 lanes
adults = df[df['Age'] > 25]
#combinated
result = df.loc[df['Age'] > 25, ['Name', 'City']]

# Check NaN-s
data = {'A': [1, 2, None, 4], 'B': [5, None, None, 8]}
df = pd.DataFrame(data)

print(df.isnull())

# delateing None
df_cleaned = df.dropna()

# Fill None
df_filled = df.fillna(0)
df_filled_mean = df.fillna(df.mean())

# Interpolation
df_interpolated = df.interpolate()

# groupby and to do it, and how it works
data =  {
    'Department': ['Sales', 'Sales', 'IT', 'IT', 'HR'],
    'Employee': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Salary': [50000, 55000, 60000, 65000, 45000]}

df = pd.DataFrame(data)

# Group Department and agrigations
grouped = df.groupby('Department')['Salary'].agg(['mean', 'sum', 'count'])
print(grouped)

# DataFrame merage/join

df1 = pd.DataFrame({'key': ['A', 'B', 'C'], 'value1': [1, 2, 3]})
df2 = pd.DataFrame({'key': ['B', 'C', 'C'], 'value2': [4, 5, 6]})

# INNER JOIN (only global keys)
inner_merge = pd.merge(df1, df2, on='key')

# LEFT JOIN (all from left + globals from righ)
left_merge = pd.merge(df1, df2, on='key')

# RIGHT JOIN (all from right + global from left)
right_merge = pd.merge(df1, df2, on='key', how='left')

# FULL OUTER JOIN (all lines to all)
outer_merge = pd.merge(df1, df2, on='key', how='outer')

# Useing Functions to all lines of DataFrame
def salary_category(row):
    if row['Salary'] > 5500:
        return 'High'
    elif row['Salary'] > 48000:
        return 'Medium'
    else:
        return 'Low'

df['Category'] = df.apply(salary_category, axis=1)

# NumPy and  ndarray (its matrix type array)
arr1 = np.array([1, 2, 3, 4, 5])          # 1D массив
arr2 = np.array([[1, 2, 3], [4, 5, 6]])   # 2D массив

# Из списка
list_data = [1, 2, 3, 4, 5]
arr_from_list = np.array(list_data)

# Специальные массивы
zeros_arr = np.zeros((3, 4))        # 3x4 массив нулей
ones_arr = np.ones((2, 3))          # 2x3 массив единиц
empty_arr = np.empty((2, 2))        # 2x2 массив без инициализации
range_arr = np.arange(0, 10, 2)     # [0, 2, 4, 6, 8]
linspace_arr = np.linspace(0, 1, 5) # [0., 0.25, 0.5, 0.75, 1.]


# BroadCasting
#massive + number
arr = np.array([1, 2, 3])
result = arr + 5 # [6, 7, 8]

# massive + massive 
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
arr_1d = np.array([10, 20, 30])

result = arr_2d + arr_1d # [[11, 22, 33], [13, 25, 36]]

# OOP CLASSES
class Dog:
    # atributes
    species = "Canis familiaris"

    #constructer
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says woof!"
        

dog1 = Dog("Rex", 3)
dog2 = Dog("Bella", 2)
print(dog1.bark())
print(dog2.bark())

# inheritance 
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        raise NotImplementedError("Subclass must implement this method")
class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

dog = Dog("Rex")

# how use __init__, __str__
class Book:
    def __int__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.pages} pages)"
book = Book("Python Basics", "John Doe", 300)
print(book)

# try/except (exeptions)
try:
    number = int(input("Write Number"))
    result = 10 / number
    print(f"Result: {result}")

except ValueError:
    print("Error: not a number")

except Exception as e:
    print(f"Error happened: {e}")
else:
    print("Ur operation bim bam bom")
finally:
    print("Block finnaly happen")

# if __name__ = "__main__" checking fail impoerted directly or its imported like module
# imagen that you created this file 
def hello():
    return "Hello from module!"

def main():
    print("This will done only if its direct lounched")
    print(hello())

if __name__ == "__main__":
    main()
# and you open it from anather file
#import module
print(module.hello()) #Hello from module!

# GC (GARBAGE COLLECTOR)
a = [1, 2, 3]
b = [4, 5, 6]

# creating ciclical link
a.append(b)
b.append(a)

#know a and b refer each other and reference counting cannt help us
# so we use GC
gc.collect()

#check
print(gc.get_stats)

# Generator - its then you dont make lists or anather lanes so generator makes some values use it and delate automaticly so they cannt be saved in memory
#list save all values in mamory
def create_list(n):
    result = []
    for i in range(n):
        result.append(i ** 2)
    return result

# generator
def create_generator(n):
    for i in range(n):
        yield i**2 #yield exept return

#using
my_list = create_list(100000)
my_gen = create_generator(1000000)

for value in my_gen:
    print(value)
    if(value > 100):
        break

# yield stoping programm and in next starting programm continue his working with this place where he stoped
def countdown(n):
    print("Start of countdawn")
    while n > 0:
        yield n # return and stop doing of function
        n -= 1

    print("Countdown ended!")

#useing
counter = coundown(5)

print(next(counter)) # 5 (first yield)
print(next(counter)) # 4 
print(next(counter)) # 3

for number in coundown(3):
    print(f"Left: {number}")

# Вывод:
# Начало countdown
# Осталось: 3
# Осталось: 2  
# Осталось: 1
# Countdown завершен!


