first_name = input("Enter your first name: ").strip()
last_name = input("Enter your last name: ").strip()
keyword = input("Enter a secret keyword: ").strip()

first_part = first_name[:3]             
last_part = last_name[-3:]              
reversed_keyword = keyword[::-1]        

password = (first_part + last_part + reversed_keyword).title() 
mixed_password = password.swapcase()  

print("""
========================================
        Simple Password Generator
----------------------------------------
""")
print(f"First Name        : {first_name}")
print(f"Last Name         : {last_name}")
print(f"Secret Keyword    : {keyword}")
print("----------------------------------------")
print(f"Generated Password: {mixed_password}")
print("========================================")
print(" Tip: Keep your password safe and private!")
