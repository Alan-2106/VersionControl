import tkinter as tk
from tkinter import messagebox
from main_form import show_main_form
from database import check_login

def show_login():
    root = tk.Tk()
    root.title("Login")
    root.geometry("300x150")
    root.resizable(True, False)

    # Cấu hình co giãn
    for i in range(2):
        root.grid_columnconfigure(i, weight=1)
    for i in range(3):
        root.grid_rowconfigure(i, weight=1)

    tk.Label(root, text="EmpNo:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
    entry_user = tk.Entry(root)
    entry_user.grid(row=0, column=1, sticky='we', padx=5, pady=5)

    tk.Label(root, text="Password:").grid(row=1, column=0, sticky='e', padx=5, pady=5)
    entry_pw = tk.Entry(root, show="*")
    entry_pw.grid(row=1, column=1, sticky='we', padx=5, pady=5)

    def handle_login():
        empno = entry_user.get()
        password = entry_pw.get()
        result = check_login(empno, password)
        if result:
            name, purview, Dept = result
            root.destroy()
            show_main_form(empno, name, purview, Dept)
        else:
            messagebox.showerror("Error!!!", "EmpNo or Password is incorrect!!!")

    tk.Button(root, text="Login", command=handle_login).grid(row=2, column=0, columnspan=2, pady=10)

    root.mainloop()