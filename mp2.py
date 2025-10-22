sentence = input("Enter a sentence: ").strip()

uppercase = sentence.upper()
lowercase = sentence.lower()
first_char = sentence[0] if sentence else "N/A"
last_char = sentence[-1] if sentence else "N/A"
reversed_sentence = sentence[::-1]
repeated_sentence = sentence * 3
formatted_output = f"Learning {sentence.replace(sentence.split()[0], '').strip()} is really FUN!" if ' ' in sentence else f"Learning {sentence} is really FUN!"

print("""
========================================
        Fun String Manipulator 
----------------------------------------
""")
print(f"Original Sentence  : {sentence}")
print(f"Uppercase          : {uppercase}")
print(f"Lowercase          : {lowercase}")
print(f"First Character    : {first_char}")
print(f"Last Character     : {last_char}")
print(f"Reversed Sentence  : {reversed_sentence}")
print(f"Repeated Sentence  : {repeated_sentence}")
print(f"Formatted Output   : {formatted_output}")
print("----------------------------------------")
print("Keep experimenting with Python strings")
print("========================================")
