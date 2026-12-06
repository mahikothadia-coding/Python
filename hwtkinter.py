from tkinter import *
from datetime import date

window = Tk()
window.title("Workshop Greetings!!")
window.geometry("500x600")


heading = Label(text = "Welcoming ..." , fg = "purple" , bg = "pink" , height=3 , width=10)
name_label = Label(text = "Participants Name" , bg = "blue")

name_entry = Entry()

def display_welcome():
    name = name_entry.get()
    text_box.delete(1.0 , END)

    greeting = "Hi  "+ name + "!\n"
    message = "Welcome to the workshop. I hope you enjoy it here!\n"
    workshop_date = "Date - " + str(date.today())

    text_box.insert(END,greeting)
    text_box.insert(END, message)
    text_box.insert(END, workshop_date)

text_box = Text(height=4, width=50)

welcome_button = Button(text="Check in", command = display_welcome, height=3,bg ="pink" , fg= "purple")

heading.pack()
name_label.pack(pady=10)
name_entry.pack()
welcome_button.pack(pady=10)
text_box.pack()

window.mainloop()