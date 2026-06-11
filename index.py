from tkinter import *
from PIL import image, ImageTk

root = Tk()
root.title("image")
root.geometry("400x400")

upload = image.open("image.jpg")

img = ImageTk.PhotoImage(upload)

label = Label(root, image=img, height=350 , width=300)
label.place(x=50, y=0)
label2 = Label(root, text="This is how you add an image to Tkintder Window")
label2.place(x=40, y=360)

root.mainloop()
