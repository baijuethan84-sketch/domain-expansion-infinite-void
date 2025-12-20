from tkinter import
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denomination Calculator")
root.configure(bg="lightblue")
root.geometry("650x400")

upload_image = Image.open("app_img.png")

upload_image = upload_image.resize((300, 300))
img = ImageTk.PhotoImage(upload_image)
label_image = Label(root, image=img, bg="lightblue")
label.place(x=175, y=50)

label1 = Label(root, text="hey user welcome to denominaton calculator app:", font=("Arial", 14), bg="lightblue")
label1.place(relx=0.5, y=10, anchor="center")

def msg():
    msgbox = messagebox.showinfo("alert", "do you want calculate the denomination count?
    if msgbox == "ok":
        topwin()

button1 = button(root, text="click here to proceed", command=msg, font=("Arial", 12), bg="lightgreen")
button1.place(x=260, y=360)

def topwin():
    top = Toplevel()
    top.title("Denomination Count")
    top.geometry("600x350+50+50")