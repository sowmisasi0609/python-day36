full_name = input("Enter your full name: ").strip().title()   
age = input("Enter your age: ").strip()                    
favorite_quote = input("Enter your favorite quote: ").strip().upper()  

print("""
========================================
            User Profile
----------------------------------------
""")

print(f"Name           : {full_name}")
print(f"Age            : {age}")
print(f"Favorite Quote : \"{favorite_quote}\"")

print("----------------------------------------")
print("✨ Keep believing in yourself! ✨")
print("========================================")
