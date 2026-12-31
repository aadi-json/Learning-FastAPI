from fastapi import FastAPI, HTTPException, Path, Query
import json

app = FastAPI()

'This is the first end point'
@app.get("/")
def greet():
    return {"welcome to home page"}

"Routing technique is same as django"
@app.get("/hello")
def student():
    return {"hello"}

"This function is used to fetch the data from student.json"
def get_data():
    with open("students.json", "r") as file:
        return json.load(file)

"This will display all the data on /student route"
@app.get("/student")
def student():
    return get_data()

"""
This function is used to get the data of the student depending upon Id
--> /student/{student_id} path
--> /student/S001 --> example

Meaning of Arguments:
-------------------------------
--> the parameter Path meas its mandetory ... is default 
--> description mens what is this field for
--> exaple: you can put example as a record
"""
@app.get("/student/{student_id}")
def get_id(student_id = Path(
                                                ..., 
                                                description="This is the ID of the student", 
                                                example=["S001"])):
    data = get_data()

    #HTTPException is used to raise some exception when the condition becomes false
    if student_id not in data:
        raise HTTPException(
            status_code= 404,
            detail= f"Student with ID {student_id} not found"
        )
    return data[student_id]


"""
Now lets understand how query parameters works: it is used to fetch records based on the filter example price 500 ---> 800 or course = Python etc

http://127.0.0.1:8000/filter?course=Python
"""

@app.get("/filter")
def filter_student(
                            course = Query(None, 
                                                    description="Show only student with this course", 
                                                    example=["Python"])):
    data = get_data()

    if course is None:
        return data

    filtered = {}
    for s, i in data.items():
        if i["course"] == course:
            filtered[s] = i

    return filtered 


"""
http://127.0.0.1:8000/sort?sort=name, marks, age&order=asc,dec
"""

SORT_FIELDS = ["marks", "age", "name"]
ORDER_FIELDS = ["asc", "desc"]

@app.get("/sort")
def sort_students(
    sort_by: str = Query(None, description="This is used to sort the record depending upon the field you enter", example=["marks"]),
    order_by: str = Query("asc", description="This is used to order te records depending upon the order", example=["asc", "desc"]),
):

    #Condition for sort
    if sort_by not in SORT_FIELDS:
        raise HTTPException(
            status_code= 404,
            detail=f"choose form {SORT_FIELDS}"
        )

    #Condition for order by
    if order_by not in ORDER_FIELDS:
        raise HTTPException(
            status_code= 404,
            detail=f"choose form {ORDER_FIELDS}"
        )

    data = get_data()

    #now convert dict into list so that it will be easy to sort
    students = []

    for student_id, info in data.items():
        info["id"] = student_id
        students.append(info)

    #sort by the chosen field

    reverse = (order_by == "desc")
    sorted_student = sorted(students, key = lambda s: s[sort_by], reverse=reverse)

    return sorted_student


"""
Now we will implemement pagination
--> it will take 2 parameters start and end
--> page will take starting value 
--> limit it will show how many records you want
"""

@app.get("/pagination")
def paginate_student(
    page: int = Query(1, ge=1, description="From page you want to start (default = 1)"), 
    limit: int = Query(2, ge=1, le=100, description="This is used to set the limit of the pages (1 to 100)")
    ):
    data = get_data()

    #now convert dict into list so that it will be easy to sort
    students = []
    
    for student_id, info in data.items():
        info["id"] = student_id
        students.append(info)

    start  = (page-1) * limit
    end = start + limit

    page_student = students[start:end]
    total_students = len(students)

    return{
        "page" : page,
        "limit": limit,
        "total_students": total_students,
        "students": page_student
    }