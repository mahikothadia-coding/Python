from tkinter import *
from tkinter import messagebox

window = Tk()
window.geometry("500x500")

def msg():
    messagebox.showwarning("Alert", "You are being hacked!!!!")

button = Button(window , text="hacking..." , font=("Grand Hotel", 20), command=msg)
button.place(x=150, y=200)
window.mainloop()

