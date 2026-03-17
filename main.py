from tkinter import Tk, Label, Button, Toplevel
import tkinter.messagebox
from PIL import Image, ImageTk
import tkinter
import os
from time import strftime
from student import Student
from train import Train
from face_recog import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Help
import subprocess
from tkinter import messagebox
from database import setup_database


class Face_Recognition_System:
    def __init__(self, root):

        setup_database()

        self.root = root
        self.root.geometry("1470x956+0+0")
        self.root.title("Face Recognition System")

        # navigation stack
        self.window_stack = []

        # First image
        img = Image.open("images/faceimg1.jpg").resize((500, 130), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        f_lbl1 = Label(self.root, image=self.photoimg)
        f_lbl1.place(x=0, y=0, width=500, height=130)

        # Second image
        img1 = Image.open("images/aditimg.jpg").resize((500, 130), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        f_lbl2 = Label(self.root, image=self.photoimg1)
        f_lbl2.place(x=500, y=0, width=500, height=130)

        # Third image
        img2 = Image.open("images/faceimg2.jpg").resize((500, 130), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        f_lbl3 = Label(self.root, image=self.photoimg2)
        f_lbl3.place(x=1000, y=0, width=500, height=130)

        # Background
        img3 = Image.open("images/bgimg1.jpg").resize((1470, 956), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1470, height=956)

        # Title
        title_lbl = Label(
            bg_img,
            text="FACE RECOGNITION ATTENDANCE SYSTEM ",
            font=("times new roman", 35, "bold"),
            bg="aquamarine",
            fg="red",
        )
        title_lbl.place(x=0, y=0, width=1530, height=45)

        # Clock
        def time():
            String = strftime("%H:%M:%S %p")
            lbl.config(text=String)
            lbl.after(1000, time)

        lbl = Label(
            bg_img,
            font=("times new roman", 14, "bold"),
            foreground="black",
            background="lightyellow",
        )
        lbl.place(x=1350, y=630, width=110, height=30)
        time()

        # Buttons
        self.create_button(
            bg_img,
            "images/studentimg.png",
            200,
            100,
            "Student Details",
            self.student_details,
        )
        self.create_button(
            bg_img,
            "images/facedetectorimg.png",
            500,
            100,
            "Face Detector",
            self.face_data,
        )
        self.create_button(
            bg_img,
            "images/attendanceimg.png",
            800,
            100,
            "Attendance",
            self.attendance_data,
        )
        self.create_button(
            bg_img, "images/helpdesk.png", 1100, 100, "Help Desk", self.help_data
        )
        self.create_button(
            bg_img, "images/traindata.png", 200, 380, "Train Data", self.train_data
        )
        self.create_button(
            bg_img, "images/photos.png", 500, 380, "Photos", self.open_img
        )
        self.create_button(
            bg_img, "images/developer.png", 800, 380, "Developer", self.developer_data
        )
        self.create_button(bg_img, "images/exit.png", 1100, 380, "Exit", self.iExit)

    # button creator (just to reduce repetition)
    def create_button(self, parent, img_path, x, y, text, command):
        img = Image.open(img_path).resize((200, 200), Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)

        button = Button(parent, image=photo, cursor="hand2", command=command)
        button.image = photo
        button.place(x=x, y=y, width=200, height=200)

        btn_text = Button(
            parent,
            text=text,
            cursor="hand2",
            command=command,
            font=("times new roman", 20, "bold"),
            bg="lightblue",
            fg="red",
        )
        btn_text.place(x=x, y=y + 200, width=200, height=40)

    # open photos folder
    def open_img(self):
        folder_path = "data"
        if os.path.exists(folder_path):
            try:
                os.startfile(folder_path)
            except AttributeError:
                try:
                    subprocess.Popen(["open", folder_path])
                except Exception:
                    subprocess.Popen(["xdg-open", folder_path])
        else:
            messagebox.showerror("Error", f"Folder not found: {folder_path}")

    def iExit(self):
        confirm = tkinter.messagebox.askyesno(
            "Face Recognition",
            "Are you sure you want to exit this project",
            parent=self.root,
        )
        if confirm:
            self.root.destroy()

    # -------- Navigation System --------

    def open_page(self, PageClass):
        new_window = Toplevel(self.root)

        # hide current window
        if self.window_stack:
            self.window_stack[-1].withdraw()
        else:
            self.root.withdraw()

        self.window_stack.append(new_window)

        new_window.page_instance = PageClass(new_window)

        def go_back():
            new_window.destroy()
            self.window_stack.pop()

            if self.window_stack:
                self.window_stack[-1].deiconify()
            else:
                self.root.deiconify()

        new_window.protocol("WM_DELETE_WINDOW", go_back)

    # button functions
    def student_details(self):
        self.open_page(Student)

    def train_data(self):
        self.open_page(Train)

    def face_data(self):
        self.open_page(Face_Recognition)

    def attendance_data(self):
        self.open_page(Attendance)

    def developer_data(self):
        self.open_page(Developer)

    def help_data(self):
        self.open_page(Help)


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
