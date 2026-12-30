# Program to demonstrate dictionary methods

student = {
    "Name": "Narasimha",
    "Age": 20,
    "Course": "Python"
}

print("Original Dictionary:", student)

# Accessing values
print("Student Name:", student.get("Name"))

# Adding an element
student["College"] = "Engineering College"
print("After Adding:", student)

# Updating an element
student.update({"Age": 21})
print("After Updating:", student)

# Displaying keys
print("Keys:", student.keys())

# Displaying values
print("Values:", student.values())

# Removing an element
student.pop("Course")
print("After Removing:", student)