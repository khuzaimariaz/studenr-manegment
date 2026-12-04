import tkinter as tk
from tkinter import messagebox
import csv
import os

filename = "students.csv"

if not os.path.exists(filename):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Roll No", "Marks"])

window = tk.Tk()
window.title("Student Management System")
window.geometry("420x560")
window.config(bg="#1e1e2f")

heading = tk.Label(window, text="Student Management System", font=("Arial", 16, "bold"), bg="#1e1e2f", fg="white")
heading.pack(pady=10)

form_frame = tk.Frame(window, bg="#1e1e2f")
form_frame.pack(pady=5)

tk.Label(form_frame, text="Naam:", font=("Arial", 11), bg="#1e1e2f", fg="white").grid(row=0, column=0, sticky="w", pady=3)
name_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
name_entry.grid(row=0, column=1, pady=3)

tk.Label(form_frame, text="Roll No:", font=("Arial", 11), bg="#1e1e2f", fg="white").grid(row=1, column=0, sticky="w", pady=3)
roll_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
roll_entry.grid(row=1, column=1, pady=3)

tk.Label(form_frame, text="Marks:", font=("Arial", 11), bg="#1e1e2f", fg="white").grid(row=2, column=0, sticky="w", pady=3)
marks_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
marks_entry.grid(row=2, column=1, pady=3)

search_frame = tk.Frame(window, bg="#1e1e2f")
search_frame.pack(pady=5)

search_entry = tk.Entry(search_frame, font=("Arial", 11), width=25)
search_entry.grid(row=0, column=0, padx=5)

listbox = tk.Listbox(window, width=48, height=12, font=("Arial", 10))
listbox.pack(pady=10)

count_label = tk.Label(window, text="Total Students: 0", font=("Arial", 12, "bold"), bg="#1e1e2f", fg="#4caf50")
count_label.pack(pady=5)

def load_students():
    listbox.delete(0, tk.END)
    count = 0
    with open(filename, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            listbox.insert(tk.END, "Roll " + row[1] + " | " + row[0] + " - Marks: " + row[2])
            count += 1
    count_label.config(text="Total Students: " + str(count))

def add_student():
    name = name_entry.get()
    roll = roll_entry.get()
    marks = marks_entry.get()

    if name == "" or roll == "" or marks == "":
        messagebox.showwarning("Warning", "Sab fields fill karo!")
        return

    try:
        float(marks)
    except:
        messagebox.showwarning("Warning", "Marks number mein likho!")
        return

    with open(filename, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[1] == roll:
                messagebox.showwarning("Warning", "Ye Roll No pehle se maujood hai!")
                return

    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, roll, marks])

    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    marks_entry.delete(0, tk.END)

    load_students()

def delete_selected():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Pehle ek student select karo!")
        return

    index = selected[0]

    with open(filename, "r") as f:
        reader = list(csv.reader(f))

    header = reader[0]
    rows = reader[1:]
    del rows[index]

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

    load_students()

def search_student():
    keyword = search_entry.get().lower()

    if keyword == "":
        load_students()
        return

    listbox.delete(0, tk.END)
    with open(filename, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if keyword in row[0].lower() or keyword in row[1].lower():
                listbox.insert(tk.END, "Roll " + row[1] + " | " + row[0] + " - Marks: " + row[2])

def delete_all():
    confirm = messagebox.askyesno("Confirm", "Sab students delete karne hain?")
    if confirm:
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Roll No", "Marks"])
        load_students()

btn_frame = tk.Frame(window, bg="#1e1e2f")
btn_frame.pack(pady=5)

add_btn = tk.Button(btn_frame, text="Add Student", font=("Arial", 11, "bold"), bg="#4caf50", fg="white", width=12, command=add_student)
add_btn.grid(row=0, column=0, padx=5)

delete_one_btn = tk.Button(btn_frame, text="Delete Selected", font=("Arial", 11, "bold"), bg="#ff9800", fg="white", width=13, command=delete_selected)
delete_one_btn.grid(row=0, column=1, padx=5)

search_btn = tk.Button(search_frame, text="Search", font=("Arial", 11, "bold"), bg="#2196f3", fg="white", command=search_student)
search_btn.grid(row=0, column=1, padx=5)

delete_all_btn = tk.Button(window, text="Delete All", font=("Arial", 11, "bold"), bg="#f44336", fg="white", width=15, command=delete_all)
delete_all_btn.pack(pady=8)

load_students()
window.mainloop()