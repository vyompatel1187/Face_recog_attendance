# from tkinter import Tk, Label
# from tkinter import ttk
# from PIL import Image, ImageTk
# from tkinter import messagebox
# import cv2
# import os


# import pickle

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# class Train:
#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("1470x956+0+0")
#         self.root.title("Face Recognition System")

#         # Title
#         title_lbl = Label(
#             self.root,
#             text=" TRAIN DATA SET ",
#             font=("times new roman", 35, "bold"),
#             bg="white",
#             fg="maroon",
#         )
#         title_lbl.place(x=0, y=0, width=1470, height=45)

#         # Image 1
#         img_top = Image.open("images/trainingimg1.png").resize(
#             (1470, 350), Image.LANCZOS
#         )
#         self.photoimg_top = ImageTk.PhotoImage(img_top)
#         f_lbl1 = Label(self.root, image=self.photoimg_top)
#         f_lbl1.place(x=0, y=45, width=1470, height=350)

#         # Train button
#         style = ttk.Style()
#         style.theme_use("clam")
#         style.configure(
#             "Blue.TButton",
#             font=("Times New Roman", 35, "bold"),
#             foreground="black",
#             background="tan",
#             relief="flat",
#         )
#         style.map(
#             "Blue.TButton",
#             background=[("active", "tan")],
#             foreground=[("active", "black")],
#         )

#         bt1_1 = ttk.Button(
#             self.root,
#             text="TRAIN DATA",
#             command=self.train_classifier,
#             cursor="hand2",
#             style="Blue.TButton",
#         )
#         bt1_1.place(x=0, y=395, width=1470, height=60)

#         # Image 2
#         img_bottom = Image.open("images/trainingimg2.png").resize(
#             (1470, 350), Image.LANCZOS
#         )
#         self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)
#         f_lbl2 = Label(self.root, image=self.photoimg_bottom)
#         f_lbl2.place(x=0, y=455, width=1470, height=350)

#     # =============== train classifier ===============
#     def train_classifier(self):

#         try:
#             import face_recognition as fr_lib
#         except ImportError:
#             messagebox.showerror(
#                 "Missing Library",
#                 "Please install face_recognition:\n\npip install face_recognition",
#                 parent=self.root,
#             )
#             return

#         data_dir = os.path.join(BASE_DIR, "data")

#         if not os.path.exists(data_dir):
#             messagebox.showerror(
#                 "Error",
#                 "data/ folder not found. Please take photo samples first.",
#                 parent=self.root,
#             )
#             return

#         encodings_list = []
#         ids_list = []

#         path = [os.path.join(data_dir, f) for f in os.listdir(data_dir)]

#         for image_path in path:
#             if image_path.endswith(".DS_Store"):
#                 continue
#             if not image_path.lower().endswith((".png", ".jpg", ".jpeg")):
#                 continue

#             try:
#                 student_id = int(os.path.split(image_path)[1].split(".")[1])
#             except (IndexError, ValueError):
#                 continue

#             img = fr_lib.load_image_file(image_path)

#             preview = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
#             cv2.imshow("Training", cv2.resize(preview, (300, 300)))
#             cv2.moveWindow("Training", 600, 400)
#             cv2.waitKey(1)

#             face_locations = fr_lib.face_locations(img, model="hog")
#             if len(face_locations) == 0:
#                 continue

#             encoding = fr_lib.face_encodings(img, face_locations)[0]
#             encodings_list.append(encoding)
#             ids_list.append(student_id)

#         cv2.destroyAllWindows()

#         if len(encodings_list) == 0:
#             messagebox.showerror(
#                 "Error",
#                 "No faces found in training data.\nPlease retake photo samples and try again.",
#                 parent=self.root,
#             )
#             return

#         pkl_path = os.path.join(BASE_DIR, "classifiers.pkl")
#         data = {"encodings": encodings_list, "ids": ids_list}
#         with open(pkl_path, "wb") as f:
#             pickle.dump(data, f)

#         messagebox.showinfo(
#             "Result",
#             f"Training completed!\n{len(encodings_list)} face(s) encoded successfully.",
#             parent=self.root,
#         )


# if __name__ == "__main__":
#     root = Tk()
#     obj = Train(root)
#     root.mainloop()




from tkinter import Tk, Label
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
from config import PKL_PATH, DATA_DIR   # ✅ single shared paths
import cv2
import os
import pickle


class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1470x956+0+0")
        self.root.title("Face Recognition System")

        # Title
        title_lbl = Label(
            self.root,
            text=" TRAIN DATA SET ",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="maroon",
        )
        title_lbl.place(x=0, y=0, width=1470, height=45)

        # Image 1
        img_top = Image.open("images/trainingimg1.png").resize(
            (1470, 350), Image.LANCZOS
        )
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl1 = Label(self.root, image=self.photoimg_top)
        f_lbl1.place(x=0, y=45, width=1470, height=350)

        # Train button
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Blue.TButton",
            font=("Times New Roman", 35, "bold"),
            foreground="black",
            background="tan",
            relief="flat",
        )
        style.map(
            "Blue.TButton",
            background=[("active", "tan")],
            foreground=[("active", "black")],
        )

        ttk.Button(
            self.root,
            text="TRAIN DATA",
            command=self.train_classifier,
            cursor="hand2",
            style="Blue.TButton",
        ).place(x=0, y=395, width=1470, height=60)

        # Image 2
        img_bottom = Image.open("images/trainingimg2.png").resize(
            (1470, 350), Image.LANCZOS
        )
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)
        f_lbl2 = Label(self.root, image=self.photoimg_bottom)
        f_lbl2.place(x=0, y=455, width=1470, height=350)

    # =============== train classifier ===============
    def train_classifier(self):
        try:
            import face_recognition as fr_lib
        except ImportError:
            messagebox.showerror(
                "Missing Library",
                "Please install face_recognition:\n\npip install face_recognition",
                parent=self.root,
            )
            return

        # data/ folder missing → wipe stale pkl and stop
        if not os.path.exists(DATA_DIR):
            if os.path.exists(PKL_PATH):
                os.remove(PKL_PATH)
            messagebox.showerror(
                "Error",
                "data/ folder not found. Please take photo samples first.",
                parent=self.root,
            )
            return

        encodings_list = []
        ids_list       = []

        for fname in os.listdir(DATA_DIR):
            if fname.endswith(".DS_Store"):
                continue
            if not fname.lower().endswith((".png", ".jpg", ".jpeg")):
                continue
            image_path = os.path.join(DATA_DIR, fname)
            try:
                student_id = int(fname.split(".")[1])
            except (IndexError, ValueError):
                continue

            img = fr_lib.load_image_file(image_path)
            preview = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
            cv2.imshow("Training", cv2.resize(preview, (300, 300)))
            cv2.moveWindow("Training", 600, 400)
            cv2.waitKey(1)

            face_locations = fr_lib.face_locations(img, model="hog")
            if not face_locations:
                continue
            encoding = fr_lib.face_encodings(img, face_locations)[0]
            encodings_list.append(encoding)
            ids_list.append(student_id)

        cv2.destroyAllWindows()

        if not encodings_list:
            # No faces → delete stale pkl so recognition cannot use old data
            if os.path.exists(PKL_PATH):
                os.remove(PKL_PATH)
            messagebox.showerror(
                "Error",
                "No faces found in training data.\n"
                "Please retake photo samples and try again.",
                parent=self.root,
            )
            return

        # Save fresh classifier inside the project folder
        with open(PKL_PATH, "wb") as f:
            pickle.dump({"encodings": encodings_list, "ids": ids_list}, f)

        messagebox.showinfo(
            "Result",
            f"Training completed!\n{len(encodings_list)} face(s) encoded.\n\n"
            f"Saved to: {PKL_PATH}",
            parent=self.root,
        )


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()