Student_data={
    "student1": {"name": "Ali", "cgpa": 2.8},
    "student2": {"name": "Ahmad", "cgpa": 3.8},
    "student3": {"name": "Azeem", "cgpa": 3.2},
    "student4": {"name": "Sheroz", "cgpa": 2.5},
    "student5": {"name": "Haider", "cgpa": 3.5}
}
for student in Student_data.values():
    if student["cgpa"]>3:
        print({student["name"]} )

      