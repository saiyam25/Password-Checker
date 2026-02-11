
import re

Password = input(" Enter Password ")

length_error = len(Password) < 8
uppercase_error = not re.search(r"[A-Z]", Password)
lowercase_error = not re.search(r"[a-z]", Password)
digits_error = not re.search(r"[0-9]", Password)
special_characters = not re.search(r"[!@#$%^&*)(]", Password)

errors = sum([length_error, uppercase_error, lowercase_error, digits_error, special_characters])

if errors >= 3:
    strength = "Week"
elif errors == 2:
    strength = "Medium"
else: 
    strength = "Strong"

print("\nPassword Strength is ", strength)

if length_error:
    print("- Password should be at least 8 characters long.")
if uppercase_error:
    print("- Add at least one uppercase letter.")
if lowercase_error:
    print("- Add at least one lowercase letter.")
if digits_error:
    print("- Add at least one number.")
if special_characters:
    print("- Add at least one special character (@, $, !, etc).")

