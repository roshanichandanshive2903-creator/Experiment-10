from tkinter import *

root = Tk()

Label(root, text="Name").pack()
Entry(root).pack()

Label(root, text="Age").pack()
Entry(root).pack()

Label(root, text="Course").pack()
Entry(root).pack()

Button(root, text="Submit").pack()

root.mainloop()