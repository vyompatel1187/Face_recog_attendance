from tkinter import Tk, Label, Frame
from PIL import Image, ImageTk


class Help:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1470x956+0+0")
        self.root.title("Face Recognition System")

        title_lbl = Label(
            self.root,
            text="Help Desk",
            font=("times new roman", 35, "bold"),
            bg="aliceblue",
            fg="maroon",
        )
        title_lbl.place(x=0, y=0, width=1470, height=50)

        # -------- First Image --------
        img_top = Image.open("images/HelpdeskBG.png").resize((1470, 580), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl1 = Label(self.root, image=self.photoimg_top)
        f_lbl1.place(x=0, y=50, width=1470, height=580)

        # -------- Frame where 2nd image was --------
        main_frame = Frame(self.root, bg="aliceblue")
        main_frame.place(x=0, y=600, width=1470, height=300)

        Label(
            main_frame,
            text="Reach us on: ",
            font=("times new roman", 20, "bold"),
            fg="black",
            bg="aliceblue",
        ).place(x=680, y=10)

        Label(
            main_frame,
            text="Name: Vyom Patel",
            font=("times new roman", 20, "bold"),
            fg="black",
            bg="aliceblue",
        ).place(x=650, y=50)

        Label(
            main_frame,
            text="Email:  12202120601061@adit.ac.in",
            font=("times new roman", 20, "bold"),
            fg="black",
            bg="aliceblue",
        ).place(x=580, y=90)

        Label(
            main_frame,
            text="Contact:  814053ABCX",
            font=("times new roman", 20, "bold"),
            fg="black",
            bg="aliceblue",
        ).place(x=630, y=130)


if __name__ == "__main__":
    root = Tk()
    obj = Help(root)
    root.mainloop()
