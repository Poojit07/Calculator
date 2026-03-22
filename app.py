import tkinter as tk

# create window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")

# display
entry = tk.Entry(root, font=("Arial", 20))
entry.pack(pady=20)

# function
def click(num):
    entry.insert(tk.END, num)

def clear():
    entry.delete(0, tk.END)

def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# buttons
buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

frame = tk.Frame(root)
frame.pack()

row = 0
col = 0

for btn in buttons:
    action = lambda x=btn: click(x) if x != "=" else equal()
    tk.Button(frame, text=btn, width=5, height=2, font=("Arial", 14),
              command=action).grid(row=row, column=col)
    col += 1
    if col > 3:
        col = 0
        row += 1

# clear button
tk.Button(root, text="Clear", command=clear).pack(pady=10)

root.mainloop()