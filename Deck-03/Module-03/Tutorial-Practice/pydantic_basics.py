# Pydantic : Validation and Parsing Library 

# Describe the shape of student once and let pydantic check every piece data for you

""" 
Step 1: The Problem
Normal Dictionary can accepts anything, Nobody cheks the data
"""

bad_student = {
    "name": "",
    "email": "not-an-email",
    "age": "Twemty",
    "marks": 300
}
print(bad_student)

from pydantic import BaseModel, Field, EmailStr, field_validator, computed_field
import json
""" 
Step 1: Base Model + Type Hints
Describe student once and Python checks every student against iy
"""

class SimpleStudent(BaseModel): # Base Model Verifies the fields
    name : str
    age : int
    marks : int

s1 = SimpleStudent(name = "Aarav", age = "25", marks =89)

print(s1.name, s1.age, s1.marks)

"""
Step 3 : FIELD() RULES
gt = greater than
ge = greater than or equal
lt = less than
lte = less than or equal
"""

class RuleStudent(BaseModel): # Custom Rules are written here
    name : str = Field(..., min_length=2, max_length=50) # ... : required
    age : int = Field(..., gt=0, lt=100)
    marks : int = Field(..., gt=0, le=100)
    course : str = "Python" # Default 
    phone : str | None = None # Optional Field and can be empty

s2 = RuleStudent(name="Rohan", age=21, marks=77)
print(s2.name, s2.age, s2.marks, s2.course, s2.phone)

"""
Step 4 : EMAILSTR
Checks the text really looks like an email
"""

class EmailStudent(BaseModel):
    name : str
    email : EmailStr

s3 = EmailStudent(name = "Kabir", email="kabir@gmail.com")
print(s3.name, s3.email)

"""
Step 5 : FINAL STUDENT MODEL
1. field_validator : Our own custom rules
2. computed fields : a value pydantic calculates for us
"""

class Student(BaseModel):
    id : int = Field(..., examples=1)
    name : str = Field(..., min_length=2, max_length=50)
    age : int = Field(..., gt=0, le=100)
    course : str | None = Field(default="Python", max_length=50) 
    marks : int = Field(..., gt=0, le=100)
    email : EmailStr

    # Custom Rule : Name must contain only letter and spaces
    @field_validator('name')
    @classmethod
    def check_name(cls, value): # value = "name"
        if not value.replace(" ", "").isalpha():
            raise ValueError('Name must contain only letter and spaces')
        return value.title() # Capitalize

    @computed_field
    @property
    def grade(self) -> str:
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "Fail"

s4 = Student(id=1, name="aarav sharma", age=21, course="python", marks=88, email="aarav@gmail.com")

print(s4.id, s4.name, s4.age, s4.course, s4.marks, s4.email, s4.grade)

"""
Step 6: MODEL DUMP()
Turn a model back into python dictionary (So that we can save it later)
"""

print(type(s4))

data = s4.model_dump()
print(data)
print(type(data))

"""
Step 7 : Check Our Real Data (students.json)
Every Student in our file go to student model
"""

with open('students.json', 'r') as file:
    raw = json.load(file)

for student in raw:
    s = Student(**student) # ** : Unpacking (like Destructuring in JS)
    print(s.id, "|", s.name, "|",  s.grade)