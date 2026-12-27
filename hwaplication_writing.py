from tkinter import *
from tkinter.filedialog import askopenfilename,  asksaveasfilename

window = Tk()
window.title("Letter Writer")
window.geometry("600x500")

window.rowconfigure(0, minsize=600, weight=1)
window.columnconfigure(1, minsize=600, weight=1)

def open_letter():
    filepath = askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if not filepath:
        return
    txt_edit.delete(1.0, END)

    with open(filepath, "r") as input_file:
        letter_text = input_file.read()
        txt_edit.insert(END, letter_text)
    window.title(f"Letter Writer - {filepath}")

def save_letter():
    filepath = asksaveasfilename(defaultextension = "txt" , filetypes=[("Text files", "*.txt"), ("All files", "*.*")])

    if not filepath:
        return
    with open(filepath, "w") as output_file:
        letter_text =txt_edit.get(1.0, END)
        output_file.write(letter_text)
    window.title(f"Letter Writer - {filepath}")

txt_edit = Text(window)
fr_buttons = Frame(window, relief=SUNKEN, bd=2,
 )

btn_open = Button(fr_buttons, text="Open",font=("grand hotel", 12), command=open_letter)
btn_save = Button(fr_buttons, text="Save",font=("grand hotel", 12), command=save_letter)

btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
btn_save.grid(row=1, column=0, sticky="ew", padx=5, pady=5)

fr_buttons.grid(row=0, column=0, sticky="ns")
txt_edit.grid(row=0, column=1, sticky="nsew")

window.mainloop()