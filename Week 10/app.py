import tkinter as tk
from tkinter import messagebox

FILE = "users.txt"


# read users from file
def read_file():
    users = {}

    try:
        with open(FILE, "r") as f:
            for line in f:
                username, password = line.strip().split(",")
                users[username] = password
    except FileNotFoundError:
        pass

    return users


# write new user to file
def write_file(username, password):
    with open(FILE, "a") as f:
        f.write(f"{username},{password}\n")


def login():
    username = entry_user.get()
    password = entry_pass.get()

    users = read_file()

    if username in users and users[username] == password:
        messagebox.showinfo("Success", "Login successful")
    else:
        messagebox.showerror("Error", "Invalid username or password")


def signup():
    username = entry_user.get()
    password = entry_pass.get()

    users = read_file()

    if username in users:
        messagebox.showerror("Error", "User already exists")
    else:
        write_file(username, password)
        messagebox.showinfo("Success", "Account created")


def main():
    global entry_user, entry_pass

    tk.Label(root, text="Username").pack(pady=5)
    entry_user = tk.Entry(root)
    entry_user.pack(pady=5)

    tk.Label(root, text="Password").pack(pady=5)
    entry_pass = tk.Entry(root, show="*")
    entry_pass.pack(pady=5)

    tk.Button(root, text="Login", command=login).pack(pady=5)
    tk.Button(root, text="Signup", command=signup).pack(pady=5)


root = tk.Tk()
root.title("Login System")
root.geometry("250x200")

main()

root.mainloop()