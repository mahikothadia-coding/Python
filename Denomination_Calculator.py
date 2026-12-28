from tkinter import *
from  tkinter import messagebox 

root = Tk()
root.title("Denomination Calculator")
root.configure(bg="#DDA0DD")
root.geometry("650x400")

# Optional image loading: tkinter supports PNG/GIF directly. JPG is supported
# when Pillow is installed; otherwise the calculator still opens normally.
try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None

try:
    if Image is not None:
        upload = Image.open("app_img.jpg")
        upload = upload.resize((300, 300))
        image = ImageTk.PhotoImage(upload)
    else:
        image = PhotoImage(file="app_img.png")
    image_label = Label(root, image=image, bg="#DDA0DD")
    image_label.place(x=100, y=20)
except Exception:
    image = None

label1 = Label(
    root,
    text="Hey user! Welcome to the Denomination Calculator.",
    bg="#DDA0DD",
    font=("Arial", 15),
)
label1.place(relx=0.5, y=20, anchor=CENTER)


def topwin():
    top = Toplevel(root)
    top.title("Denomination Calculator")
    top.configure(bg="#FFC0CB")
    top.geometry("600x350")

    label = Label(
        top,
        text="Enter the total amount",
        font=("Arial", 15),
        bg="#FFC0CB",
    )
    label.place(x=230, y=50)

    entry = Entry(top)
    entry.place(x=200, y=80)

    l1 = Label(top, text="2000", font=("Arial", 10), bg="#FFC0CB")
    l2 = Label(top, text="500", font=("Arial", 10), bg="#FFC0CB")
    l3 = Label(top, text="100", font=("Arial", 10), bg="#FFC0CB")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    def calculator():
        try:
            amount = int(entry.get())
            if amount < 0:
                raise ValueError

            note2000 = amount // 2000
            amount %= 2000
            note500 = amount // 500
            amount %= 500
            note100 = amount // 100

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)
            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid non-negative number")

    btn = Button(
        top,
        text="Calculate",
        command=calculator,
        bg="brown",
        fg="white",
        font=("Arial", 12),
    )
    btn.place(x=240, y=120)

    result_label = Label(top, text="Denominations", bg="#FFC0CB", font=("Arial", 12))
    result_label.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)
    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)


def msg():
    response = messagebox.askyesno(
        "Alert",
        "Do you want to calculate the denomination count?",
    )
    if response:
        topwin()


button1 = Button(
    root,
    text="Lets get started!",
    font=("Arial", 10),
    bg="#ADD8E6",
    fg="black",
    command=msg,
)
button1.place(x=260, y=360)

root.mainloop()
