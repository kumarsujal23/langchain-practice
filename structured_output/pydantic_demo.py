from pydantic import BaseModel,EmailStr,Field
from typing import Optional
import json
# class Student(BaseModel):

#     name:str
# new_student={'name':'sujal'}   
# student=Student(**new_student)
# print(student)
class Student(BaseModel):

    name: str = 'nitish'
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=5, description='A decimal value representing the cgpa of the student')


new_student = {'age':'32', 'email':'abc@gmail.com'}

student = Student(**new_student)

print(student)
student_dict = dict(student)# dictionary format

print(student_dict['age'])

student_json = student.model_dump_json()
print(student_json)
student_json = json.loads(student_json)
a=[v for k,v in student_json.items()]
print(a)