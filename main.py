import tkinter as tk
from tkinter import ttk

import task_1
import task_2
import task_3
import task_4

# ---------- ФУНКЦИИ ----------
def run_task1():
    text.delete(1.0, tk.END)
    text.insert(tk.END, task_1.check_sites())

def run_task2():
    text.delete(1.0, tk.END)
    text.insert(tk.END, task_2.get_system_info())

def run_task3():
    text.delete(1.0, tk.END)
    text.insert(tk.END, task_3.get_all_currency())

def run_task4():
    username = entry.get()
    text.delete(1.0, tk.END)
    text.insert(tk.END, task_4.get_user(username))

# ---------- GUI ----------
root = tk.Tk()
root.title("Практическая 2.3")
root.geometry("700x500")

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Сайты", command=run_task1).grid(row=0, column=0)
tk.Button(frame, text="Система", command=run_task2).grid(row=0, column=1)
tk.Button(frame, text="Валюты", command=run_task3).grid(row=0, column=2)

entry = tk.Entry(frame)
entry.grid(row=1, column=0)

tk.Button(frame, text="GitHub", command=run_task4).grid(row=1, column=1)

text = tk.Text(root)
text.pack(fill="both", expand=True)

root.mainloop()
