from fastapi import FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, field_validator, computed_field, Field, EmailStr
import json

app = FastAPI()

@app.get('/') # Endpoint : Where on the URL the below message must be displayed
def greet():
    return {"Hello World"}

@app.get('/morning')
def morning():
    return {"Good Morning"}

def load_data(): # Helper Function
    with open('students.json', 'r') as file:
        return json.load(file)

@app.get('/students')
def students():
    return load_data()

# Path Parameter : http://127.0.0.1:8000/students/21
@app.get('/students/{student_id}')
def get_id(
    student_id : int = Path(
        ..., 
        description="Student Id", 
        examples=1
        ) # Parameter is mandatory
    ):

    data = load_data()

    for student in data:
        if student["id"] == student_id:
            return student
    raise HTTPException(404, detail= f"Student with id '{student_id}' not found")

# Query Parameter : http://127.0.0.1:8000/filter?age=21
@app.get('/filter')
def filter_student(
    age : int | None = Query
        (
            default=None, 
            description="Filters students by age", 
            examples=10
        )
    ):
    data = load_data()

    if age is None:
        return data

    age = int(age)
    result = []
    for student in data:
        # print(student)
        if student["age"] == age:
            result.append(student)

    return result

# http://127.0.0.1:8000/sort?sort_by=marks,age,name&order=asc,desc
SORT_FIELDS = ["marks", "age", "name"]
SORT_ORDER = ["asc", "desc"]

@app.get('/sort')
def sort_students(
    sort_by : str = Query(None, description="Sort by fiels", examples=["name"]), 
    order : str = Query("asc", description="Sort order", examples=["asc", "desc"])
):

    # If the given sort by input doesn't belongs to SORT_FIELDS
    if sort_by not in SORT_FIELDS:
        raise HTTPException(
            status_code=404,
            detail=f"Invalid Sort By '{sort_by}', Choose From {SORT_FIELDS} "
        )

    # If the given sort order input doesn't belongs to SORT_ORDER
    if order not in SORT_ORDER:
        raise HTTPException(
            status_code=404,
            detail=f"Invalid Order '{order}', Order must be '{SORT_ORDER[0]}' or '{SORT_ORDER[1]}'"
        ) 
    
    # Suppose we have a dictionary like { "S001" : {"name" : "Het", "age" : 20}} and we have to convert it to list and add id in list like [{name : "Het", age : 29, id : "S001"}]

    # temp_data = {
    #     "S001": {
    #         "name": "Rahul Sharma",
    #         "age": 21,
    #         "email": "rahul.sharma@example.com",
    #         "course": "Python Development",
    #         "marks": 85
    #     },
    #     "S002": {
    #         "name": "Priya Patel",
    #         "age": 20,
    #         "email": "priya.patel@example.com",
    #         "course": "Data Science",
    #         "marks": 92
    #     },
    #     "S003": {
    #         "name": "Aarav Mehta",
    #         "age": 22,
    #         "email": "aarav.mehta@example.com",
    #         "course": "Web Development",
    #         "marks": 78
    #     }
    # }
    data = load_data()
    student_list = [] 
    
    for student in data:
        # for student_id, info in temp_data.items():
            # Step 1 : Put id into data
            # info["id"] = student_id
            # student.append[info]
        student_list.append(student)

    # Step 2 : Sort the list by choosen field
    reverse = (order == "desc") # True if order is desc and False if it is asc
    sorted_students = sorted(student_list, key = lambda s: s[sort_by], reverse=reverse)

    return sorted_students

# Pagination 
# http://127.0.0.1:8000/paginate?page=1&limit=2
# Page : Which Page
# Limit : How many records per page
# Formula : start = (page-1) * limit, end = start + limit

@app.get('/paginate')
def paginate_student(page : int = Query(default=1, ge=1, description="Page number"), limit : int = Query(2, ge=1, le=100, description="Limit of a Page")):
    data = load_data()
    student_list = []
    # Turn a json in list
    for student in data:
        student_list.append(student)

    start = (page-1) * limit
    end = start + limit

    current_page = student_list[start:end]

    total_students = len(student_list)

    return {
        "page" : page,
        "limit" : limit,
        "total_students" : total_students,
        "students" : current_page
    }

"""
REQUEST BODY 
POST -> Data comes in the body (A JSON Object sent with request)

When a function argument is a pydantic model, FastAPI reads from body and validates automatically, Bad Data -> 422
"""

class Student(BaseModel):
    id : int = Field(..., examples=[1])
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
        
@app.post('/create', status_code=201)
def create_student(student : Student):
    pass