
from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("School Routine Checker!!")
window.geometry("500x400")
 
heading = Label(window,text="My School Routine",font=("Grand Hotel", 20, "bold"))
heading.pack(pady=10)
 
instruction = Label(window,text="Enter school task:")
instruction.pack()

t_e = Entry(window, width=35)
t_e.pack(pady=8)
 
key_label = Label(window, text="Last letter pressed: None")
key_label.pack(pady=5)



def h_k(event):
    "Display the character associated with the key pressed."
    key_label.config(text="Last letter pressed: " + event.char)
 
t_e.bind("<Key>", h_k)

 
def h_c(event):
    "Update the message when the routine area is clicked."
    r_m.config(text="Routine area selected!")
 
r_m = Label(window, text="Click here to check your routine",bg="#83e7e2",width=32,height=3)
r_m.pack(pady=10)

r_m.bind("<Button-1>", h_c)

 
def check_routine():
    """Display the task or show a warning when it is missing."""
    task = t_e.get()
 
    if task == "":
        messagebox.showwarning("Missing Task","Please enter an after-school task.")
    else:
        r_m.config(text="Next task: " + task)

c_b = Button(window,text="Check My Routine",bg="lightpink",command=check_routine)
c_b.pack(pady=10)

window.mainloop()
