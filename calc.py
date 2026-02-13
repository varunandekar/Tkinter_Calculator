import tkinter as tk
import math

root = tk.Tk()
root.title("Calculator")
root.configure(bg="black")

def click(x):
    entry.insert(tk.END, x)

def clear():
    entry.delete(0, tk.END)

def backspace():
    if entry.get():
        entry.delete(len(entry.get()) - 1, tk.END)

def sin_func():
    try:
        value = float(entry.get())
        result = math.tan(math.radians(value))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def cos_func():
    try:
        value = float(entry.get())
        result = round(math.cos(math.radians(value)), 10)

        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def tan_func():
    try:
        value = float(entry.get())
        result = math.tan(math.radians(value))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

entry = tk.Entry(
    root, font=("Arial",20),
    bg="black", fg="white",
    bd=0, justify="right"
    )
entry.grid(row=0, column=0, columnspan=4, pady=10)

buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

r = 1
c = 0

for b in buttons:
    cmd = calc if b=="=" else lambda x=b: click(x)
    tk.Button(
        root, text=b, command=cmd,
        font=("Arial",18),
        bg="orange" if b in "-+*/=" else "black",
        fg="white", bd=0,
        width=5, height=2
    ).grid(row=r, column=c, padx=5, pady=5)

    c += 1
    if c == 4:
        c = 0
        r += 1

tk.Button(root, text="sin", command=sin_func,
          font=("Arial",16), bg="grey", fg="white",
          width=5, height=2).grid(row=r, column=0)

tk.Button(root, text="cos", command=cos_func,
          font=("Arial",16), bg="grey", fg="white",
          width=5, height=2).grid(row=r, column=1)

tk.Button(root, text="tan", command=tan_func,
          font=("Arial",16), bg="grey", fg="white",
          width=5, height=2).grid(row=r, column=2)

tk.Button(root, text="DEL", command=backspace,
          font=("Arial",16), bg="grey", fg="white",
          width=5, height=2).grid(row=r, column=3)

r += 1

tk.Button(root, text="AC", command=clear,
          bg="grey", fg="white",
          font=("Arial",18),
          width=22, height=2
          ).grid(row=r, column=0, columnspan=4, pady=5)

root.mainloop()
