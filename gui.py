
import tkinter as tk
import re

def hide_password():
    if enter_password.cget('show') == "*":
        enter_password.config(show="")
        eye_button.config(text="Hide")

    else:
        enter_password.config(show="*")
        eye_button.config(text="show")

root = tk.Tk()
root.title("Password strength Checker")
root.geometry("500x400")

label = tk.Label(root, text="Enter Password", font=22)
label.pack(pady=20)

password_frame = tk.Frame(root)
password_frame.pack(pady=10)

enter_password = tk.Entry(password_frame, show="*", width=40)
enter_password.pack(pady=10, side="left")

eye_button = tk.Button(password_frame, text="show", command=hide_password)
eye_button.pack(side="left", padx=10)

def check_password():

    password = enter_password.get()

    length_error = len(password) < 8
    uppercase_error = not re.search(r"[A-Z]", password)
    lowercase_error = not re.search(r"[a-z]", password)
    digits_error = not re.search(r"[0-9]", password)
    special_characters = not re.search(r"[!@#$%^&*)(]", password)

    errors = sum([length_error, uppercase_error, lowercase_error, digits_error, special_characters])

    if errors >= 3:
        strength = "Week"
        color = "red"
    elif errors == 2:
        strength = "Medium"
        color = "orange"
    else: 
        strength = "Strong"
        color = "green"

    result_label.config(text=f"Strength : {strength}", fg=color)

    messages = []

    if length_error:
        messages.append(" Minimum 8 characters required")
    if uppercase_error:
        messages.append(" Add at least one uppercase letter")
    if lowercase_error:
        messages.append(" Add at least one lowercase letter")
    if  digits_error:
        messages.append(" Add at least one number")
    if special_characters:
        messages.append(" Add special character (Like: @, $, !)")

message_label = tk.Label(root, text="", fg="Grey", justify="left")
message_label.pack(pady=10)

button = tk.Button(root, text="Check Strength", command=check_password)
button.pack(pady=10)

result_label = tk.Label(root, text="Strength", font=("Arial",16))
result_label.pack(pady=10)

root.mainloop()

