from tkinter import *

def add():
    result.set(int(e1.get()) + int(e2.get()))

root = Tk()

e1 = Entry(root)
e2 = Entry(root)
e1.pack()
e2.pack()

result = StringVar()

Button(root, text="Add", command=add).pack()
Label(root, textvariable=result).pack()

root.mainloop()