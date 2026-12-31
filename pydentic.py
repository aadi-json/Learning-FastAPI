"""
PYDENTIC  Funcdametals

Why do we need pydentic?
-------------------------------------
The reason we need pydentic is the normal dictionary accepts any values. There is no one to verify it 

Example:
-----------

Original Data:
------------------
"S001": {
    "name": "Aarav Sharma",
    "age": 25,
    "course": "Django",
    "marks": 100,
    "email": "aarav1234@example.com"
  }

User enters:
----------------
"S002": {
    "name": "",
    "age": 25,
    "course": "Django",
    "marks": ,
    "email": "aarav1234hoho.com"
  }

First, let's ask a question to yourself is this data valid ? can we store it in our DB? the ans is no right this is why pydentic is important. It checks the incoming data and validates it
"""



