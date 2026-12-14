from tkinter import * 
window = Tk()
window.title("Event Handler")
window.geometry("300x300")

def handle_keypress(event):
    print("key pressed:", event.char)

window.bind("<Key>", handle_keypress)

def handle_click(event):
    print("button has been clicked")

button = Button(window, text="Click Me" , font=("Comic sans", 20))
button.pack()

button.bind("<Button-1>", handle_click)
window.mainloop()
