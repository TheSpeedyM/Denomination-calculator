from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denomination calculator")
root.configure(bg="light blue")
root.geometry("650x400")

upload = Image.open("app_img.jpg")

upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)
label2 = Label(root, image=image, bg="light blue")
label2.place(x=180, y=20)

label1 = Label(root,
        text = "Welcome to the denomination calculator Application",
        bg="light blue",)
label1.place(relx=0.5, y=340, anchor=CENTER)

def msg():
    msgbox = messagebox.showinfo(
        "Alert", "Do you want to use the denomination calculator application?")
    if msgbox == "ok":
        topwin()

button1 = Button(root,
    text="Let's get started",
    command=msg,
    bg="brown", fg="white",
)
button1.place(x=260, y=360)

def topwin():
    top = Toplevel(root)
    top.title("Denomination calculator")
    top.configure(bg="grey")
    top.geometry("600x400")

    label = Label(top, text="Enter amount", bg="light grey")
    entry = Entry(top)
    lbl = Label(top, text="Here are the number of notes for each denomination", bg="light grey")

    l1 = Label(top, text="2000", bg="light grey")
    l2 = Label(top, text="500", bg="light grey")
    l3 = Label(top, text="100", bg="light grey")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    def calculate():
        try:
            amount = int(entry.get())
            note2000 = amount // 2000
            amount = amount % 2000
            note500 = amount // 500
            amount = amount % 500
            note100 = amount // 100
            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)
            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a valid integer amount.")

    btn = Button(top, text="Calculate", command=calculate, bg="brown", fg="white")

    label.place(x=230, y=20)
    entry.place(x=200, y=80)
    lbl.place(x=140, y=170)
    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)
    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)
    btn.place(x=280, y=300)
def calculate():
    try:
        global amount
        amount = int(entry.get())
        note2000 = amount // 2000
        amount = amount % 2000
        note500 = amount // 500
        amount = amount % 500
        note100 = amount // 100
        
        t1.delete(0, END)
        t2.delete(0, END)
        t3.delete(0, END)
        t1.insert(END, str(note2000))
        t2.insert(END, str(note500))
        t3.insert(END, str(note100))
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter a valid integer amount.")
    btn = Button(top, text="Calculate", command=calculate, bg="brown", fg="white")



root.mainloop()