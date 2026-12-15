students = [
    {"name": "john", "age": 15, "grade": 9},
    {"name": "john", "age": 15, "grade": 9},
    {"name": "john", "age": 15, "grade": 9},
    {"name": "john", "age": 15, "grade": 9},
    {"name": "john", "age": 15, "grade": 9},
    {"name": "john", "age": 15, "grade": 9},
]

for student in students:
    name=student["name"]
    age=student["age"]
    grade=student["grade"]

    print(f"{name},{age},{grade}")