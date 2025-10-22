name = input("Enter Student Name: ").strip().title()
age = input("Enter Age: ").strip()
course = input("Enter Course Name: ").strip().title()
university = input("Enter University Name: ").strip().title()

profile = f"""
========================================
         🎓 Student Profile 🎓
----------------------------------------
Name       : {name}
Age        : {age}
Course     : {course}
University : {university}
----------------------------------------
Note: Keep working hard and learning new things! 
========================================
"""

print(profile)
