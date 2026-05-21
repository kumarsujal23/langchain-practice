from typing import TypedDict

class Person(TypedDict):

    name:str
    age: int

new_person : Person={'name':'Sujal','age':21}
print(new_person)   
# It does'nt Validate. Only when hover above it then tells which data type to use. See below code works
new_person1 : Person={'name':'Sujal','age':'21'}
print(new_person1)  