# Tkinter aur math module import kiya
import tkinter as tk
import math

# Jab koi button click ho to ye function chalega
def click(event):
    text = event.widget["text"]  # Click kiya gaya button ka text le liya
    if text == "=":  # Agar "=" button dabaya
        try:
            result = eval(screen.get())  # Expression ko solve kiya
            screen_var.set(result)  # Result screen pe show kiya
        except:
            screen_var.set("Error")  # Galat expression ho to error show
    elif text == "C":  # Agar "C" button dabaya
        screen_var.set("")  # Screen ko clear kar do
    elif text == "√":  # Agar square root button dabaya
        try:
            result = math.sqrt(float(screen.get()))  # Square root nikala
            screen_var.set(result)  # Result screen pe show kiya
        except:
            screen_var.set("Error")  # Galti ho to error show
    else:
        screen_var.set(screen_var.get() + text)  # Baaki buttons ka text screen me add kar do

# Keyboard se input lene ke liye function
def key_press(event):
    if event.char in '0123456789+-*/.':  # Agar number ya operator press hua
        screen_var.set(screen_var.get() + event.char)  # Screen me add karo
    elif event.keysym == "Return":  # Enter press hua to solve karo
        try:
            result = eval(screen.get())  # Expression evaluate karo
            screen_var.set(result)  # Result show karo
        except:
            screen_var.set("Error")  # Error show karo
    elif event.keysym == "BackSpace":  # Agar backspace dabaya
        screen_var.set(screen_var.get()[:-1])  # Akhri character hata do

# Main calculator window create ki
root = tk.Tk()
root.title("SHAHZEB's DARK CALCULATOR")  # Window ka title diya
root.geometry("350x470")  # Window ka size set kiya
root.configure(bg="#1e1e1e")  # Dark background set kiya

# Screen ke liye variable banaya
screen_var = tk.StringVar()

# Screen banayi jahan number/show dikhega
screen = tk.Entry(
    root, textvar=screen_var, font="Arial 24",
    bg="#2b2b2b", fg="white", insertbackground="white",
    relief="flat", justify="right"
)
screen.pack(fill="both", ipadx=8, ipady=15, pady=15, padx=15)  # Screen ka layout set kiya

# Keyboard se input lene ke liye binding kiya
root.bind("<Key>", key_press)

# Button frame banaya jahan sab buttons honge
button_frame = tk.Frame(root, bg="#1e1e1e")
button_frame.pack()

# Buttons ka 2D list banaya - rows ke according
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['C', '0', '=', '+'],
    ['√']
]

# Har row ke liye buttons create kiye
for row in buttons:
    frame = tk.Frame(button_frame, bg="#1e1e1e")  # Row ke liye ek frame banaya
    frame.pack(pady=3)
    for btn in row:
        # Har button banaya style ke sath
        b = tk.Button(
            frame, text=btn, font="Arial 18", width=5, height=2,
            bg="#333", fg="white", activebackground="#555", relief="flat"
        )
        b.pack(side="left", padx=6, pady=5)  # Button ka layout diya
        b.bind("<Button-1>", click)  # Jab button dabaye to click function chale

# App ko run karne ke liye loop start kiya
root.mainloop()