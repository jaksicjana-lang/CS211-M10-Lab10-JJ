"""
Project Name: CS 211 Module 10 Lab 10: Sets and Maps Demo in Python
File Name: node.py
Author: Jana Jaksic
Data Created: Oct 27, 2025
Date Modified:

Purpose: Demo of Sets and Maps(Dictionaries in Python)


Dependencies: demo function for sets and one for maps
Usage: [How to run or use this file/project]
Inputs: [Describe expected input, if any]
Outputs: [Describe output, if any]
Notes: [Any additional important information]

"""


"""

SETS IN PYTHON:
- stores single values
- duplicates are not allowed
- main use: membership testing and unique
Ex: {1,2,3}
"""
def demo_sets():
    print("Demonstrate sets")

    # Create set
    numbers = {1,2,3,2,1}
    print(f"Numbers Set: {numbers}")

    # Set Operations
    set_a = {1,2,3,4}
    set_b = {3,4,5,6}
    print(f"Set A : {set_a}")
    print(f"Set B : {set_b}")
    # Actual Operations
    # Will Print ALL ELEMENTS
    print(f"Union Set A : {set_a | set_b}")
    # Will Print COMMON ELEMENTS
    print(f"Intersection: {set_a & set_b}")
    # Will Print IN A but NOT B
    print(f"Difference: {set_a - set_b}")

    # Adding and Removing of elements
    numbers.add(4)
    numbers.remove(1)
    print(f"Modified Numbers: {numbers}")

    # Quick check
    print (f"Is 2 is in set of numbers?: {2 in numbers}")

"""
MAPS (DICTIONARIES) IN PYTHON
- stores KEY-VALUE pairs
- Keys have to be unique but values can be duplicates
- Main Use:  storing and retrieving associated data

Ex: {"name": "Zach", "age": 25, "major": "Computer Science"}
"""
def demo_maps():
    print("Demonstrate maps")
    # Create dictionaries
    student = {"name": "Zach", "age": 25, "major": "Computer Science", "gpa": 0.05}
    print(f"Student : {student}")

    # Access values
    print(f"Name: {student['name']}")
    print(f"Email: {student.get('email', 'Not Found')}")


    # ADD/UPDATES/DELETES
    # Add a new key
    student['major-symbol'] = "CS"
    # Updating Existing Key
    student['age'] = 24
    del student ['gpa']
    print(f"Updated Student:{student}")

    # Simple GPA Check
    gpa = student['gpa_new'] = 3.9

    if gpa >= 3.9:
        print("Summa Cum Laude")
    elif gpa >= 3.7:
        print("Magna Cum Laude")
    elif gpa >= 3.5:
        print("Cum Laude")
    elif gpa >= 2.0:
        print("Good Standing")
    else:
        print("Academically Dismissed")


    # Iterate through dictionary
    for key, value in student.items():
        print(f"{key}: {value}")

# MAIN
if __name__ == "__main__":
    demo_sets()
    demo_maps()
