from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("Main")

def topwin():
    top = Toplevel()
    top.geometry("180x100")
    top.title("Toplevel")
    l1 = Label(top, text="This is the toplevel window", font=("Grand Hotel", 8))
    l1.pack()
    top.mainloop()

l2 = Label(root,text ="This is a root window", font=("Grand Hotel", 8))
l2.pack()

btn = Button(root, text = "click here to open another window", font=("Grand Hotel",8), command=topwin)
btn.pack()

root.mainloop()
