from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("360x500")
root.configure(bg="#202020")
root.resizable(False, False)

expression = ""

# ---------------- Functions ---------------- #

def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)

def clear():
    global expression
    expression = ""
    display_var.set("")

def backspace():
    global expression
    expression = expression[:-1]
    display_var.set(expression)

def plus_minus():
    global expression
    if expression:
        if expression.startswith("-"):
            expression = expression[1:]
        else:
            expression = "-" + expression
        display_var.set(expression)

def percentage():
    global expression
    try:
        expression = str(eval(expression) / 100)
        display_var.set(expression)
    except:
        display_var.set("Error")
        expression = ""

def equal():
    global expression
    try:
        result = str(eval(expression))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")
        expression = ""

# ---------------- Display ---------------- #

display_var = StringVar()

display = Entry(
    root,
    textvariable=display_var,
    font=("Segoe UI", 30),
    bg="#202020",
    fg="white",
    bd=0,
    justify="right",
    insertbackground="white"
)

display.pack(fill="both", ipadx=8, ipady=25, padx=10, pady=15)

# ---------------- Button Style ---------------- #

btn_font = ("Segoe UI", 12)

number_bg = "#333333"
operator_bg = "#FF9500"
special_bg = "#A5A5A5"

# ---------------- Button Frame ---------------- #

frame = Frame(root, bg="#202020")
frame.pack()

buttons = [
    [("C", special_bg, clear), ("⌫", special_bg, backspace), ("%", special_bg, percentage), ("÷", operator_bg, lambda: press("/"))],
    [("7", number_bg, lambda: press("7")), ("8", number_bg, lambda: press("8")), ("9", number_bg, lambda: press("9")), ("×", operator_bg, lambda: press("*"))],
    [("4", number_bg, lambda: press("4")), ("5", number_bg, lambda: press("5")), ("6", number_bg, lambda: press("6")), ("-", operator_bg, lambda: press("-"))],
    [("1", number_bg, lambda: press("1")), ("2", number_bg, lambda: press("2")), ("3", number_bg, lambda: press("3")), ("+", operator_bg, lambda: press("+"))],
    [("+/-", number_bg, plus_minus), ("0", number_bg, lambda: press("0")), (".", number_bg, lambda: press(".")), ("=", operator_bg, equal)]
]

for r, row in enumerate(buttons):
    for c, (text, color, command) in enumerate(row):
        Button(
            frame,
            text=text,
            command=command,
            font=btn_font,
            bg=color,
            fg="white" if color != special_bg else "black",
            activebackground=color,
            activeforeground="white",
            bd=0,
            relief="flat",
            width=5,
            height=2
        ).grid(row=r, column=c, padx=6, pady=6)

root.mainloop()