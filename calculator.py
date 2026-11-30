
import tkinter as tk
from tkinter import messagebox

#Create the main window
root = tk.Tk()
root.title("Calculator")
root.geometry("320x430")
root.resizable(True, True)
root.configure(bg="#202A44")

#Display screen
expression = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=expression,
    font=("Arial", 22),
    justify="center",
    state="readonly"
)
display.pack(fill="x", padx=10, pady=15, ipady=10)


 #Add a number or operator
def press(value):
    expression.set(expression.get() + str(value))


#Clear the display
def clear():
    expression.set("")


#Delete the last character
def delete():
    expression.set(expression.get()[:-1])


#Calculate the answer
def calculate():
    try:
        result = eval(expression.get())

        if isinstance(result, complex):
            raise ValueError("Complex results are not supported")

        expression.set(str(result))

    except ZeroDivisionError:
        messagebox.showerror("Error", "Cannot divide by zero!")
        clear()

    except Exception:
        messagebox.showerror("Error", "Invalid calculation!")
        clear()


#Add a decimal point
def decimal():
    current = expression.get()
    expression.set(current + ".")


#Create calculator buttons
buttons = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("CLEAR", "0", ".", "+"),
    ("DELETE", "=")
]

# Display buttons
for row_index, row in enumerate(buttons):
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both", padx=5)

    for value in row:
        if value == "CLEAR":
            command = clear
        elif value == "DELETE":
            command = delete
        elif value == "=":
            command = calculate
        elif value == ".":
            command = decimal
        else:
            command = lambda v=value: press(v)

        # Set button colors
        if value == "=":
            bg_color = "Green"  
            text_color = "white"

        elif value == "CLEAR":
            bg_color = "Red"  
            text_color = "white"

        elif value in ["+", "-", "*", "/"]:
            bg_color = "Blue"  
            text_color = "white"

        elif value == "DELETE":
            bg_color = "Orange"  
            text_color = "white"

        else:
            bg_color = "Grey"  
            text_color = "white"

        button = tk.Button(
            frame,
            text=value,
            font=("Arial", 16, "bold"),
            bg=bg_color,
            fg=text_color,
            activebackground="#95A5A6",
            activeforeground="white",
            command=command,
            relief="flat",
            bd=0
        )
        button.pack(
            side="left",
            expand=True,
            fill="both",
            padx=3,
            pady=3
        )

        frame.pack(
        expand=True,
        fill="both",
        padx=5,
        pady=3
        )

root.mainloop()
