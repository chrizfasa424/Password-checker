import math
import re
import hashlib
import requests
import tkinter as tk
from tkinter import ttk, messagebox

COMMON_PASSWORDS = {
    'password', '123456', '123456789', 'qwerty', 'abc123', '111111', 'letmein', 'admin',
    'welcome', 'monkey', 'dragon', 'football', 'iloveyou', 'login', 'princess'
}

def calculate_entropy(password: str) -> float:
    charset = 0
    if re.search(r'[a-z]', password):
        charset += 26
    if re.search(r'[A-Z]', password):
        charset += 26
    if re.search(r'\d', password):
        charset += 10
    if re.search(r'[^a-zA-Z\d]', password):
        charset += 32
    if charset == 0:
        return 0
    return len(password) * math.log2(charset)

def check_common_password(password: str) -> bool:
    return password.lower() in COMMON_PASSWORDS

def check_pwned_password(password: str) -> int:
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix, suffix = sha1_password[:5], sha1_password[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url)
    if response.status_code != 200:
        return -1
    hashes = (line.split(':') for line in response.text.splitlines())
    for hash_suffix, count in hashes:
        if hash_suffix == suffix:
            return int(count)
    return 0

def password_strength(password: str) -> dict:
    entropy = calculate_entropy(password)
    is_common = check_common_password(password)
    breach_count = check_pwned_password(password)

    if is_common:
        rating = "Very Weak"
    elif entropy < 28:
        rating = "Weak"
    elif 28 <= entropy < 36:
        rating = "Moderate"
    elif 36 <= entropy < 60:
        rating = "Strong"
    else:
        rating = "Very Strong"

    feedback = []
    if len(password) < 8:
        feedback.append("Password is too short. Use at least 8 characters.")
    if not re.search(r'[A-Z]', password):
        feedback.append("Add uppercase letters for better security.")
    if not re.search(r'[a-z]', password):
        feedback.append("Add lowercase letters for better security.")
    if not re.search(r'\d', password):
        feedback.append("Include numbers to increase strength.")
    if not re.search(r'[^a-zA-Z\d]', password):
        feedback.append("Include special characters for more randomness.")
    if is_common:
        feedback.append("Avoid common passwords.")
    if breach_count > 0:
        feedback.append(f"This password appeared in data breaches {breach_count} times. Avoid using it.")

    return {
        'Entropy (bits)': round(entropy, 2),
        'Is Common': is_common,
        'Breach Count': breach_count,
        'Strength Rating': rating,
        'Feedback': feedback or ["Good job! Your password is strong."]
    }

def toggle_password_visibility():
    if entry.cget('show') == '*':
        entry.config(show='')
        toggle_btn.config(text='Hide Password')
    else:
        entry.config(show='*')
        toggle_btn.config(text='Show Password')

def copy_to_clipboard():
    password = entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Empty", "No password to copy.")

def set_progress_color(color):
    style.configure("custom.Horizontal.TProgressbar", troughcolor='#ffe6f0', background=color)

def update_strength_meter(event=None):
    password = entry.get()
    if not password:
        strength_var.set("")
        progress['value'] = 0
        breach_status_var.set("")
        return
    result = password_strength(password)
    strength_var.set(f"Strength: {result['Strength Rating']} (Entropy: {result['Entropy (bits)']} bits)")

    if result['Breach Count'] == -1:
        breach_status_var.set("Breach Check: API Error")
    elif result['Breach Count'] > 0:
        breach_status_var.set(f"⚠️ Found in breaches {result['Breach Count']} times")
    else:
        breach_status_var.set("✅ Not found in known breaches")

    rating = result['Strength Rating']
    if rating == "Very Weak":
        progress['value'] = 10
        set_progress_color("#ff4d6d")
    elif rating == "Weak":
        progress['value'] = 30
        set_progress_color("#ff99cc")
    elif rating == "Moderate":
        progress['value'] = 50
        set_progress_color("#ffb3ff")
    elif rating == "Strong":
        progress['value'] = 75
        set_progress_color("#b366ff")
    else:
        progress['value'] = 100
        set_progress_color("#66ccff")

    feedback_text.delete("1.0", tk.END)
    for fb in result['Feedback']:
        feedback_text.insert(tk.END, f"- {fb}\n")

root = tk.Tk()
root.title("Advanced Password Strength Analyzer")
root.geometry("520x480")
root.config(bg="#ffe6f0")

comic_font = ("Comic Sans MS", 12)

label = tk.Label(root, text="Enter Password:", font=comic_font, bg="#ffe6f0")
label.pack(pady=5)

entry = tk.Entry(root, show="*", width=40, font=comic_font)
entry.pack(pady=5)
entry.bind("<KeyRelease>", update_strength_meter)

button_frame = tk.Frame(root, bg="#ffe6f0")
button_frame.pack(pady=5)

toggle_btn = tk.Button(button_frame, text="Show Password", command=toggle_password_visibility, bg="#ffccf2", font=comic_font)
toggle_btn.grid(row=0, column=0, padx=5)

copy_btn = tk.Button(button_frame, text="Copy Password", command=copy_to_clipboard, bg="#ccf2ff", font=comic_font)
copy_btn.grid(row=0, column=1, padx=5)

strength_var = tk.StringVar()
strength_label = tk.Label(root, textvariable=strength_var, font=("Comic Sans MS", 12, "bold"), bg="#ffe6f0")
strength_label.pack(pady=5)

breach_status_var = tk.StringVar()
breach_label = tk.Label(root, textvariable=breach_status_var, font=comic_font, bg="#ffe6f0", fg="red")
breach_label.pack(pady=5)

style = ttk.Style()
style.configure("custom.Horizontal.TProgressbar", troughcolor='#ffe6f0', background="#ff4d6d", thickness=20)
progress = ttk.Progressbar(root, length=300, mode='determinate', style="custom.Horizontal.TProgressbar")
progress.pack(pady=5)

feedback_label = tk.Label(root, text="Feedback:", font=comic_font, bg="#ffe6f0")
feedback_label.pack(pady=5)

feedback_text = tk.Text(root, height=6, width=50, font=("Comic Sans MS", 11), bg="#ffffff", relief="sunken", bd=2)
feedback_text.pack(pady=5)

root.mainloop()
