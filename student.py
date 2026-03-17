# from tkinter import (
#     Tk,
#     StringVar,
#     Label,
#     Frame,
#     LabelFrame,
#     OptionMenu,
#     RIDGE,
#     W,
#     HORIZONTAL,
#     VERTICAL,
#     BOTTOM,
#     RIGHT,
#     X,
#     Y,
#     BOTH,
#     END,
# )
# from tkinter import ttk
# from PIL import Image, ImageTk
# from tkinter import messagebox
# from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME
# import mysql.connector
# import cv2
# import os

# # Always resolve paths relative to THIS file's directory
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# class Student:
#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("1470x956+0+0")
#         self.root.title("Face Recognition System")

#         # ===========variables==============
#         self.var_dep = StringVar()
#         self.var_subject = StringVar()
#         self.var_year = StringVar()
#         self.var_semester = StringVar()
#         self.var_std_id = StringVar()
#         self.var_student_name = StringVar()
#         self.var_div = StringVar()
#         self.var_roll = StringVar()
#         self.var_gender = StringVar()
#         self.var_dob = StringVar()
#         self.var_email = StringVar()
#         self.var_phone = StringVar()
#         self.var_address = StringVar()
#         self.var_teacher = StringVar()
#         self.var_radio1 = StringVar()

#         # First image
#         img = Image.open("images/faceimg3.png").resize((500, 130), Image.LANCZOS)
#         self.photoimg = ImageTk.PhotoImage(img)
#         f_lbl1 = Label(self.root, image=self.photoimg)
#         f_lbl1.place(x=0, y=0, width=500, height=130)

#         # Second image
#         img1 = Image.open("images/aditimg2.jpg").resize((500, 130), Image.LANCZOS)
#         self.photoimg1 = ImageTk.PhotoImage(img1)
#         f_lbl2 = Label(self.root, image=self.photoimg1)
#         f_lbl2.place(x=500, y=0, width=500, height=130)

#         # Third image
#         img2 = Image.open("images/faceimg4.jpg").resize((500, 130), Image.LANCZOS)
#         self.photoimg2 = ImageTk.PhotoImage(img2)
#         f_lbl3 = Label(self.root, image=self.photoimg2)
#         f_lbl3.place(x=1000, y=0, width=500, height=130)

#         # Background image
#         img3 = Image.open("images/bgimg2.jpg").resize((1470, 956), Image.LANCZOS)
#         self.photoimg3 = ImageTk.PhotoImage(img3)
#         bg_img = Label(self.root, image=self.photoimg3)
#         bg_img.place(x=0, y=130, width=1470, height=956)

#         # Title
#         title_lbl = Label(
#             bg_img,
#             text=" STUDENT MANAGEMENT SYSTEM ",
#             font=("times new roman", 35, "bold"),
#             bg="lightyellow",
#             fg="green",
#         )
#         title_lbl.place(x=0, y=0, width=1470, height=45)

#         main_frame = Frame(bg_img, bd=2, bg="white")
#         main_frame.place(x=0, y=40, width=1470, height=956)

#         # left label frame
#         Left_frame = LabelFrame(
#             main_frame,
#             bd=2,
#             bg="white",
#             fg="black",
#             relief=RIDGE,
#             text="Student Details",
#             font=("times new roman", 20, "bold"),
#         )
#         Left_frame.place(x=4, y=10, width=720, height=610)

#         img_left = Image.open("images/studentimg1.jpg").resize(
#             (710, 130), Image.LANCZOS
#         )
#         self.photoimg_left = ImageTk.PhotoImage(img_left)
#         f_lbl1 = Label(Left_frame, image=self.photoimg_left)
#         f_lbl1.place(x=3, y=0, width=710, height=130)

#         # current course frame
#         current_course_frame = LabelFrame(
#             Left_frame,
#             bd=2,
#             bg="white",
#             fg="brown",
#             relief=RIDGE,
#             text="Current Course",
#             font=("times new roman", 13, "bold"),
#         )
#         current_course_frame.place(x=5, y=140, width=705, height=115)

#         # Department
#         dep_label = Label(
#             current_course_frame,
#             bg="white",
#             fg="black",
#             text="Department :",
#             font=("times new roman", 13, "bold"),
#         )
#         dep_label.grid(row=0, column=0, padx=10, sticky=W)
#         self.var_dep.set("Select Department")
#         dep_menu = OptionMenu(
#             current_course_frame,
#             self.var_dep,
#             "Select Department",
#             "AIDS",
#             "IT",
#             "FPT",
#             "CSD",
#             "ME",
#         )
#         dep_menu.config(
#             font=("times new roman", 13, "bold"),
#             bg="white",
#             fg="black",
#             activebackground="white",
#             activeforeground="black",
#             width=20,
#         )
#         dep_menu.grid(row=0, column=1, padx=2, pady=10, sticky=W)

#         # Subject
#         sub_label = Label(
#             current_course_frame,
#             bg="white",
#             fg="black",
#             text="Subject :",
#             font=("times new roman", 13, "bold"),
#         )
#         sub_label.grid(row=0, column=2, padx=40, sticky=W)
#         self.var_subject.set("Select Subject")
#         sub_menu = OptionMenu(
#             current_course_frame,
#             self.var_subject,
#             "Select Subject",
#             "DAA",
#             "SE",
#             "DS",
#             "CVIP",
#             "SCPM",
#         )
#         sub_menu.config(
#             font=("times new roman", 13, "bold"),
#             bg="white",
#             fg="black",
#             activebackground="white",
#             activeforeground="black",
#             width=20,
#         )
#         sub_menu.grid(row=0, column=3, padx=2, pady=10, sticky=W)

#         # Year
#         year_label = Label(
#             current_course_frame,
#             bg="white",
#             fg="black",
#             text="Year :",
#             font=("times new roman", 13, "bold"),
#         )
#         year_label.grid(row=1, column=0, padx=10, sticky=W)
#         self.var_year.set("Select Year")
#         year_menu = OptionMenu(
#             current_course_frame,
#             self.var_year,
#             "Select Year",
#             "2020-21",
#             "2021-22",
#             "2022-23",
#             "2023-24",
#             "2024-25",
#             "2025-26",
#         )
#         year_menu.config(
#             font=("times new roman", 13, "bold"),
#             bg="white",
#             fg="black",
#             activebackground="white",
#             activeforeground="black",
#             width=20,
#         )
#         year_menu.grid(row=1, column=1, padx=2, pady=10, sticky=W)

#         # Semester
#         semester_label = Label(
#             current_course_frame,
#             bg="white",
#             fg="black",
#             text="Semester :",
#             font=("times new roman", 13, "bold"),
#         )
#         semester_label.grid(row=1, column=2, padx=40, sticky=W)
#         self.var_semester.set("Select Semester")
#         semester_menu = OptionMenu(
#             current_course_frame,
#             self.var_semester,
#             "Select Semester",
#             "1st",
#             "2nd",
#             "3rd",
#             "4th",
#             "5th",
#             "6th",
#             "7th",
#             "8th",
#         )
#         semester_menu.config(
#             font=("times new roman", 13, "bold"),
#             bg="white",
#             fg="black",
#             activebackground="white",
#             activeforeground="black",
#             width=20,
#         )
#         semester_menu.grid(row=1, column=3, padx=2, pady=10, sticky=W)

#         # class student Information frame
#         class_student_frame = LabelFrame(
#             Left_frame,
#             bd=2,
#             bg="white",
#             fg="brown",
#             relief=RIDGE,
#             text="Class Student Information",
#             font=("times new roman", 13, "bold"),
#         )
#         class_student_frame.place(x=5, y=270, width=705, height=310)

#         style = ttk.Style()
#         style.theme_use("clam")
#         style.configure(
#             "Custom.TEntry",
#             fieldbackground="white",
#             foreground="black",
#             font=("times new roman", 13, "bold"),
#         )

#         # Student ID
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="Student ID :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=0, column=0, padx=10, pady=5, sticky=W)
#         ttk.Entry(
#             class_student_frame,
#             textvariable=self.var_std_id,
#             font=("times new roman", 13, "bold"),
#             width=20,
#             style="Custom.TEntry",
#         ).grid(row=0, column=1, padx=10, pady=5, sticky=W)

#         # Student Name
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="Student Name :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=0, column=2, padx=30, pady=5, sticky=W)
#         ttk.Entry(
#             class_student_frame,
#             textvariable=self.var_student_name,
#             font=("times new roman", 13, "bold"),
#             width=20,
#             style="Custom.TEntry",
#         ).grid(row=0, column=3, padx=10, pady=5, sticky=W)

#         # Class Division
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="Class Division :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=1, column=0, padx=10, pady=5, sticky=W)
#         self.var_div.set("Select Division")
#         div_menu = OptionMenu(
#             class_student_frame, self.var_div, "Select Division", "A", "B", "C"
#         )
#         div_menu.config(
#             font=("times new roman", 13, "bold"),
#             bg="white",
#             fg="black",
#             activebackground="white",
#             activeforeground="black",
#             width=15,
#         )
#         div_menu.grid(row=1, column=1, padx=9, pady=5, sticky=W)

#         # Roll No
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="Roll no :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=1, column=2, padx=30, pady=5, sticky=W)
#         ttk.Entry(
#             class_student_frame,
#             textvariable=self.var_roll,
#             font=("times new roman", 13, "bold"),
#             width=20,
#             style="Custom.TEntry",
#         ).grid(row=1, column=3, padx=10, pady=5, sticky=W)

#         # Gender
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="Gender :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=2, column=0, padx=10, pady=5, sticky=W)
#         self.var_gender.set("Select Gender")
#         gender_menu = OptionMenu(
#             class_student_frame,
#             self.var_gender,
#             "Select Gender",
#             "Male",
#             "Female",
#             "Others",
#         )
#         gender_menu.config(
#             font=("times new roman", 13, "bold"),
#             bg="white",
#             fg="black",
#             activebackground="white",
#             activeforeground="black",
#             width=15,
#         )
#         gender_menu.grid(row=2, column=1, padx=9, pady=5, sticky=W)

#         # DOB
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="DOB :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=2, column=2, padx=30, pady=5, sticky=W)
#         ttk.Entry(
#             class_student_frame,
#             textvariable=self.var_dob,
#             font=("times new roman", 13, "bold"),
#             width=20,
#             style="Custom.TEntry",
#         ).grid(row=2, column=3, padx=10, pady=5, sticky=W)

#         # Email
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="Email :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=3, column=0, padx=10, pady=5, sticky=W)
#         ttk.Entry(
#             class_student_frame,
#             textvariable=self.var_email,
#             font=("times new roman", 13, "bold"),
#             width=20,
#             style="Custom.TEntry",
#         ).grid(row=3, column=1, padx=10, pady=5, sticky=W)

#         # Phone
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="Phone Number :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=3, column=2, padx=30, pady=5, sticky=W)
#         ttk.Entry(
#             class_student_frame,
#             textvariable=self.var_phone,
#             font=("times new roman", 13, "bold"),
#             width=20,
#             style="Custom.TEntry",
#         ).grid(row=3, column=3, padx=10, pady=5, sticky=W)

#         # Address
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="Address :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=4, column=0, padx=10, pady=5, sticky=W)
#         ttk.Entry(
#             class_student_frame,
#             textvariable=self.var_address,
#             font=("times new roman", 13, "bold"),
#             width=20,
#             style="Custom.TEntry",
#         ).grid(row=4, column=1, padx=10, pady=5, sticky=W)

#         # Teacher
#         Label(
#             class_student_frame,
#             bg="white",
#             fg="black",
#             text="Teacher Name :",
#             font=("times new roman", 13, "bold"),
#         ).grid(row=4, column=2, padx=30, pady=5, sticky=W)
#         ttk.Entry(
#             class_student_frame,
#             textvariable=self.var_teacher,
#             font=("times new roman", 13, "bold"),
#             width=20,
#             style="Custom.TEntry",
#         ).grid(row=4, column=3, padx=10, pady=5, sticky=W)

#         # Radio buttons
#         ttk.Radiobutton(
#             class_student_frame,
#             variable=self.var_radio1,
#             text="Take Photo Sample",
#             value="Yes",
#         ).grid(row=7, column=0, padx=10, pady=10)
#         ttk.Radiobutton(
#             class_student_frame,
#             variable=self.var_radio1,
#             text="No Photo Sample",
#             value="No",
#         ).grid(row=7, column=1, padx=10, pady=10)

#         # Button style
#         style.configure(
#             "Blue.TButton",
#             font=("Times New Roman", 15, "bold"),
#             foreground="white",
#             background="blue",
#             height=20,
#             relief="flat",
#             borderwidth=0,
#         )
#         style.map(
#             "Blue.TButton",
#             foreground=[("active", "white")],
#             background=[("active", "#0000cc")],
#         )

#         # Buttons row 1
#         btn_frame = Frame(class_student_frame, bd=0, relief=RIDGE, bg="white")
#         btn_frame.place(x=2, y=210, width=700, height=35)
#         ttk.Button(
#             btn_frame,
#             text="Save",
#             command=self.add_data,
#             width=20,
#             style="Blue.TButton",
#         ).grid(row=0, column=0, padx=1)
#         ttk.Button(
#             btn_frame,
#             text="Update",
#             command=self.update_data,
#             width=20,
#             style="Blue.TButton",
#         ).grid(row=0, column=1, padx=1)
#         ttk.Button(
#             btn_frame,
#             text="Delete",
#             command=self.delete_data,
#             width=20,
#             style="Blue.TButton",
#         ).grid(row=0, column=2, padx=1)
#         ttk.Button(
#             btn_frame,
#             text="Reset",
#             command=self.reset_data,
#             width=20,
#             style="Blue.TButton",
#         ).grid(row=0, column=3, padx=1)

#         # Buttons row 2
#         btn_frame1 = Frame(class_student_frame, bd=0, relief=RIDGE, bg="white")
#         btn_frame1.place(x=182, y=250, width=340, height=35)
#         ttk.Button(
#             btn_frame1,
#             text="Take Photo Sample",
#             command=self.generate_dataset,
#             width=40,
#             style="Blue.TButton",
#         ).grid(row=1, column=0, padx=1)

#         # right label frame
#         Right_frame = LabelFrame(
#             main_frame,
#             bd=2,
#             bg="white",
#             fg="black",
#             relief=RIDGE,
#             text="Student Details",
#             font=("times new roman", 20, "bold"),
#         )
#         Right_frame.place(x=735, y=10, width=720, height=610)

#         img_right = Image.open("images/studentimg2.jpg").resize(
#             (710, 130), Image.LANCZOS
#         )
#         self.photoimg_right = ImageTk.PhotoImage(img_right)
#         f_lbl1 = Label(Right_frame, image=self.photoimg_right)
#         f_lbl1.place(x=3, y=0, width=710, height=130)

#         # Search frame
#         Search_frame = LabelFrame(
#             Right_frame,
#             bd=2,
#             bg="white",
#             fg="brown",
#             relief=RIDGE,
#             text="Search ",
#             font=("times new roman", 13, "bold"),
#         )
#         Search_frame.place(x=5, y=140, width=705, height=70)

#         Label(
#             Search_frame,
#             bg="aqua",
#             fg="black",
#             text="Search By :",
#             font=("times new roman", 15, "bold"),
#         ).grid(row=0, column=0, padx=10, pady=5, sticky=W)
#         self.var_search = StringVar()
#         self.var_search.set("Select")
#         search_menu = OptionMenu(
#             Search_frame, self.var_search, "Select", "Roll no", "Phone no"
#         )
#         search_menu.config(
#             font=("times new roman", 13, "bold"),
#             bg="white",
#             fg="black",
#             activebackground="white",
#             activeforeground="black",
#             width=15,
#         )
#         search_menu.grid(row=0, column=1, padx=10, pady=10, sticky=W)

#         search_entry = ttk.Entry(
#             Search_frame, font=("times new roman", 13, "bold"), width=15
#         )
#         search_entry.grid(row=0, column=2, padx=20, pady=5, sticky=W)

#         ttk.Button(Search_frame, text="Search", width=12, style="Blue.TButton").grid(
#             row=0, column=3, padx=4
#         )
#         ttk.Button(Search_frame, text="ShowAll", width=12, style="Blue.TButton").grid(
#             row=0, column=4, padx=4
#         )

#         # Table frame
#         table_frame = LabelFrame(
#             Right_frame, bd=2, bg="white", fg="black", relief=RIDGE
#         )
#         table_frame.place(x=5, y=220, width=705, height=350)

#         scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
#         scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

#         self.student_table = ttk.Treeview(
#             table_frame,
#             column=(
#                 "dep",
#                 "subject",
#                 "year",
#                 "sem",
#                 "id",
#                 "name",
#                 "div",
#                 "roll",
#                 "gender",
#                 "dob",
#                 "email",
#                 "phone",
#                 "address",
#                 "teacher",
#                 "photo",
#             ),
#             xscrollcommand=scroll_x.set,
#             yscrollcommand=scroll_y.set,
#         )
#         scroll_x.pack(side=BOTTOM, fill=X)
#         scroll_y.pack(side=RIGHT, fill=Y)
#         scroll_x.config(command=self.student_table.xview)
#         scroll_y.config(command=self.student_table.yview)

#         self.student_table.heading("dep", text="Department")
#         self.student_table.heading("subject", text="Subject")
#         self.student_table.heading("year", text="Year")
#         self.student_table.heading("sem", text="Semester")
#         self.student_table.heading("id", text="StudentId")
#         self.student_table.heading("name", text="Name")
#         self.student_table.heading("div", text="Division")
#         self.student_table.heading("roll", text="Roll No")
#         self.student_table.heading("gender", text="Gender")
#         self.student_table.heading("dob", text="DOB")
#         self.student_table.heading("email", text="Email")
#         self.student_table.heading("phone", text="Phone")
#         self.student_table.heading("address", text="Address")
#         self.student_table.heading("teacher", text="Teacher")
#         self.student_table.heading("photo", text="PhotoSampleStatus")
#         self.student_table["show"] = "headings"

#         self.student_table.column("dep", width=100)
#         self.student_table.column("subject", width=100)
#         self.student_table.column("year", width=100)
#         self.student_table.column("sem", width=100)
#         self.student_table.column("id", width=100)
#         self.student_table.column("name", width=150)
#         self.student_table.column("div", width=100)
#         self.student_table.column("roll", width=150)
#         self.student_table.column("gender", width=100)
#         self.student_table.column("dob", width=100)
#         self.student_table.column("email", width=200)
#         self.student_table.column("phone", width=100)
#         self.student_table.column("address", width=100)
#         self.student_table.column("teacher", width=100)
#         self.student_table.column("photo", width=100)
#         self.student_table.pack(fill=BOTH, expand=1)

#         self.student_table.bind("<ButtonRelease>", self.get_cursor)
#         self.fetch_data()

#     # ================== add data =================
#     def add_data(self):
#         if (
#             self.var_dep.get() == "Select Department"
#             or self.var_student_name.get() == ""
#             or self.var_std_id.get() == ""
#         ):
#             messagebox.showerror("Error", "All Fields are required", parent=self.root)
#         else:
#             try:
#                 conn = mysql.connector.connect(
#                     host=DB_HOST,
#                     user=DB_USER,
#                     password=DB_PASSWORD,
#                     database=DB_NAME
#                 )
#                 my_cursor = conn.cursor()
#                 my_cursor.execute(
#                     "insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
#                     (
#                         self.var_dep.get(),
#                         self.var_subject.get(),
#                         self.var_year.get(),
#                         self.var_semester.get(),
#                         self.var_std_id.get(),
#                         self.var_student_name.get(),
#                         self.var_div.get(),
#                         self.var_roll.get(),
#                         self.var_gender.get(),
#                         self.var_dob.get(),
#                         self.var_email.get(),
#                         self.var_phone.get(),
#                         self.var_address.get(),
#                         self.var_teacher.get(),
#                         self.var_radio1.get(),
#                     ),
#                 )
#                 conn.commit()
#                 self.fetch_data()
#                 conn.close()
#                 messagebox.showinfo(
#                     "Success",
#                     "Student details have been added Successfully",
#                     parent=self.root,
#                 )
#             except Exception as es:
#                 messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)

#     # ============== fetch data =================
#     def fetch_data(self):
#         try:
#             conn = mysql.connector.connect(
#                 host=DB_HOST,
#                 user=DB_USER,
#                 password=DB_PASSWORD,
#                 database=DB_NAME
#             )
#             my_cursor = conn.cursor()
#             my_cursor.execute("select * from student")
#             data = my_cursor.fetchall()
#             if len(data) != 0:
#                 self.student_table.delete(*self.student_table.get_children())
#                 for i in data:
#                     self.student_table.insert("", END, values=i)
#                 conn.commit()
#             conn.close()
#         except Exception as es:
#             messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)

#     # =============== get cursor ================
#     def get_cursor(self, event=""):
#         cursor_focus = self.student_table.focus()
#         content = self.student_table.item(cursor_focus)
#         data = content["values"]
#         if not data:
#             return
#         self.var_dep.set(data[0])
#         self.var_subject.set(data[1])
#         self.var_year.set(data[2])
#         self.var_semester.set(data[3])
#         self.var_std_id.set(data[4])
#         self.var_student_name.set(data[5])
#         self.var_div.set(data[6])
#         self.var_roll.set(data[7])
#         self.var_gender.set(data[8])
#         self.var_dob.set(data[9])
#         self.var_email.set(data[10])
#         self.var_phone.set(data[11])
#         self.var_address.set(data[12])
#         self.var_teacher.set(data[13])
#         self.var_radio1.set(data[14])

#     # ================ update data ============
#     def update_data(self):
#         if (
#             self.var_dep.get() == "Select Department"
#             or self.var_student_name.get() == ""
#             or self.var_std_id.get() == ""
#         ):
#             messagebox.showerror("Error", "All Fields are required", parent=self.root)
#         else:
#             try:
#                 Update = messagebox.askyesno(
#                     "Update",
#                     "Do you want to update this student details",
#                     parent=self.root,
#                 )
#                 if Update > 0:
#                     conn = mysql.connector.connect(
#                         host=DB_HOST,
#                         user=DB_USER,
#                         password=DB_PASSWORD,
#                         database=DB_NAME
#                     )
#                     my_cursor = conn.cursor()
#                     my_cursor.execute(
#                         "UPDATE student SET Dep=%s, Subject=%s, Year=%s, Semester=%s, Student_id=%s, Name=%s, Division=%s, Roll=%s, Gender=%s, DOB=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, Photosample=%s WHERE Student_id=%s",
#                         (
#                             self.var_dep.get(),
#                             self.var_subject.get(),
#                             self.var_year.get(),
#                             self.var_semester.get(),
#                             self.var_std_id.get(),
#                             self.var_student_name.get(),
#                             self.var_div.get(),
#                             self.var_roll.get(),
#                             self.var_gender.get(),
#                             self.var_dob.get(),
#                             self.var_email.get(),
#                             self.var_phone.get(),
#                             self.var_address.get(),
#                             self.var_teacher.get(),
#                             self.var_radio1.get(),
#                             self.var_std_id.get(),
#                         ),
#                     )
#                     conn.commit()
#                     self.fetch_data()
#                     conn.close()
#                     messagebox.showinfo(
#                         "Success",
#                         "Student details successfully updated",
#                         parent=self.root,
#                     )
#                 else:
#                     return
#             except Exception as es:
#                 messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)

#     # =============== delete data ================
#     def delete_data(self):
#         if self.var_std_id.get() == "":
#             messagebox.showerror(
#                 "Error", "Student ID must be required", parent=self.root
#             )
#         else:
#             try:
#                 Delete = messagebox.askyesno(
#                     "Student Delete Page",
#                     "Do you want to delete this student",
#                     parent=self.root,
#                 )
#                 if Delete > 0:
#                     conn = mysql.connector.connect(
#                         host=DB_HOST,
#                         user=DB_USER,
#                         password=DB_PASSWORD,
#                         database=DB_NAME
#                     )
#                     my_cursor = conn.cursor()
#                     my_cursor.execute(
#                         "DELETE FROM student WHERE Student_id=%s",
#                         (self.var_std_id.get(),),
#                     )
#                     conn.commit()
#                     self.fetch_data()
#                     conn.close()
#                     messagebox.showinfo(
#                         "Delete",
#                         "Successfully deleted student details",
#                         parent=self.root,
#                     )
#                 else:
#                     return
#             except Exception as es:
#                 messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)

#     # ========== reset data ==============
#     def reset_data(self):
#         self.var_dep.set("Select Department")
#         self.var_subject.set("Select Subject")
#         self.var_year.set("Select Year")
#         self.var_semester.set("Select Semester")
#         self.var_std_id.set("")
#         self.var_student_name.set("")
#         self.var_div.set("Select Division")
#         self.var_roll.set("")
#         self.var_gender.set("Select Gender")
#         self.var_dob.set("")
#         self.var_email.set("")
#         self.var_phone.set("")
#         self.var_address.set("")
#         self.var_teacher.set("")
#         self.var_radio1.set("")

#     # ================= Generate dataset =======================

#     def generate_dataset(self):
#         if (
#             self.var_dep.get() == "Select Department"
#             or self.var_student_name.get() == ""
#             or self.var_std_id.get() == ""
#         ):
#             messagebox.showerror("Error", "All Fields are required", parent=self.root)
#             return

#         try:
#             import face_recognition as fr_lib
#         except ImportError:
#             messagebox.showerror(
#                 "Missing Library",
#                 "Please install face_recognition:\n\npip install face_recognition",
#                 parent=self.root,
#             )
#             return

#         try:
#             conn = mysql.connector.connect(
#                 host=DB_HOST,
#                 user=DB_USER,
#                 password=DB_PASSWORD,
#                 database=DB_NAME
#             )
#             my_cursor = conn.cursor()
#             my_cursor.execute("SELECT * FROM student")
#             myresult = my_cursor.fetchall()
#             student_count = len(myresult)

#             my_cursor.execute(
#                 "UPDATE student SET Dep=%s, Subject=%s, Year=%s, Semester=%s, Student_id=%s, Name=%s, Division=%s, Roll=%s, Gender=%s, DOB=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, Photosample=%s WHERE Student_id=%s",
#                 (
#                     self.var_dep.get(),
#                     self.var_subject.get(),
#                     self.var_year.get(),
#                     self.var_semester.get(),
#                     self.var_std_id.get(),
#                     self.var_student_name.get(),
#                     self.var_div.get(),
#                     self.var_roll.get(),
#                     self.var_gender.get(),
#                     self.var_dob.get(),
#                     self.var_email.get(),
#                     self.var_phone.get(),
#                     self.var_address.get(),
#                     self.var_teacher.get(),
#                     self.var_radio1.get(),
#                     self.var_std_id.get(),
#                 ),
#             )
#             conn.commit()
#             self.fetch_data()
#             self.reset_data()
#             conn.close()

#             data_dir = os.path.join(BASE_DIR, "data")
#             os.makedirs(data_dir, exist_ok=True)
#             cap = cv2.VideoCapture(0)
#             img_id = 0

#             while True:
#                 ret, frame = cap.read()
#                 if not ret:
#                     break

#                 rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#                 face_locations = fr_lib.face_locations(rgb_frame, model="hog")

#                 for top, right, bottom, left in face_locations:
#                     img_id += 1
#                     face_crop = frame[top:bottom, left:right]
#                     face_resized = cv2.resize(face_crop, (450, 450))
#                     face_gray = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)

#                     file_name_path = os.path.join(
#                         data_dir, f"user.{student_count}.{img_id}.jpg"
#                     )
#                     cv2.imwrite(file_name_path, face_gray)

#                     cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
#                     cv2.putText(
#                         frame,
#                         f"Capturing: {img_id}/150",
#                         (left, top - 10),
#                         cv2.FONT_HERSHEY_SIMPLEX,
#                         0.8,
#                         (0, 255, 0),
#                         2,
#                     )

#                 cv2.imshow("Capturing Face Samples - Press Enter to stop", frame)

#                 if cv2.waitKey(1) == 13 or img_id >= 150:
#                     break

#             cap.release()
#             cv2.destroyAllWindows()
#             messagebox.showinfo(
#                 "Result",
#                 f"Dataset generation completed!\n{img_id} images captured.",
#                 parent=self.root,
#             )

#         except Exception as es:
#             messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)


# if __name__ == "__main__":
#     root = Tk()
#     obj = Student(root)
#     root.mainloop()




from tkinter import (
    Tk,
    StringVar,
    Label,
    Frame,
    LabelFrame,
    OptionMenu,
    RIDGE,
    W,
    HORIZONTAL,
    VERTICAL,
    BOTTOM,
    RIGHT,
    X,
    Y,
    BOTH,
    END,
)
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME, PKL_PATH, DATA_DIR
import mysql.connector
import cv2
import os
import glob

# Always resolve paths relative to THIS file's directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1470x956+0+0")
        self.root.title("Face Recognition System")
        # ===========variables==============
        self.var_dep = StringVar()
        self.var_subject = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_student_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()
        self.var_radio1 = StringVar()
        # First image
        img = Image.open("images/faceimg3.png").resize((500, 130), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        f_lbl1 = Label(self.root, image=self.photoimg)
        f_lbl1.place(x=0, y=0, width=500, height=130)
        # Second image
        img1 = Image.open("images/aditimg2.jpg").resize((500, 130), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        f_lbl2 = Label(self.root, image=self.photoimg1)
        f_lbl2.place(x=500, y=0, width=500, height=130)
        # Third image
        img2 = Image.open("images/faceimg4.jpg").resize((500, 130), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        f_lbl3 = Label(self.root, image=self.photoimg2)
        f_lbl3.place(x=1000, y=0, width=500, height=130)
        # Background image
        img3 = Image.open("images/bgimg2.jpg").resize((1470, 956), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1470, height=956)
        # Title
        title_lbl = Label(
            bg_img,
            text=" STUDENT MANAGEMENT SYSTEM ",
            font=("times new roman", 35, "bold"),
            bg="lightyellow",
            fg="green",
        )
        title_lbl.place(x=0, y=0, width=1470, height=45)
        main_frame = Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=0, y=40, width=1470, height=956)
        # left label frame
        Left_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            fg="black",
            relief=RIDGE,
            text="Student Details",
            font=("times new roman", 20, "bold"),
        )
        Left_frame.place(x=4, y=10, width=720, height=610)
        img_left = Image.open("images/studentimg1.jpg").resize(
            (710, 130), Image.LANCZOS
        )
        self.photoimg_left = ImageTk.PhotoImage(img_left)
        f_lbl1 = Label(Left_frame, image=self.photoimg_left)
        f_lbl1.place(x=3, y=0, width=710, height=130)
        # current course frame
        current_course_frame = LabelFrame(
            Left_frame,
            bd=2,
            bg="white",
            fg="brown",
            relief=RIDGE,
            text="Current Course",
            font=("times new roman", 13, "bold"),
        )
        current_course_frame.place(x=5, y=140, width=705, height=115)
        # Department
        dep_label = Label(
            current_course_frame,
            bg="white",
            fg="black",
            text="Department :",
            font=("times new roman", 13, "bold"),
        )
        dep_label.grid(row=0, column=0, padx=10, sticky=W)
        self.var_dep.set("Select Department")
        dep_menu = OptionMenu(
            current_course_frame,
            self.var_dep,
            "Select Department",
            "AIDS",
            "IT",
            "FPT",
            "CSD",
            "ME",
        )
        dep_menu.config(
            font=("times new roman", 13, "bold"),
            bg="white",
            fg="black",
            activebackground="white",
            activeforeground="black",
            width=20,
        )
        dep_menu.grid(row=0, column=1, padx=2, pady=10, sticky=W)
        # Subject
        sub_label = Label(
            current_course_frame,
            bg="white",
            fg="black",
            text="Subject :",
            font=("times new roman", 13, "bold"),
        )
        sub_label.grid(row=0, column=2, padx=40, sticky=W)
        self.var_subject.set("Select Subject")
        sub_menu = OptionMenu(
            current_course_frame,
            self.var_subject,
            "Select Subject",
            "DAA",
            "SE",
            "DS",
            "CVIP",
            "SCPM",
        )
        sub_menu.config(
            font=("times new roman", 13, "bold"),
            bg="white",
            fg="black",
            activebackground="white",
            activeforeground="black",
            width=20,
        )
        sub_menu.grid(row=0, column=3, padx=2, pady=10, sticky=W)
        # Year
        year_label = Label(
            current_course_frame,
            bg="white",
            fg="black",
            text="Year :",
            font=("times new roman", 13, "bold"),
        )
        year_label.grid(row=1, column=0, padx=10, sticky=W)
        self.var_year.set("Select Year")
        year_menu = OptionMenu(
            current_course_frame,
            self.var_year,
            "Select Year",
            "2020-21",
            "2021-22",
            "2022-23",
            "2023-24",
            "2024-25",
            "2025-26",
        )
        year_menu.config(
            font=("times new roman", 13, "bold"),
            bg="white",
            fg="black",
            activebackground="white",
            activeforeground="black",
            width=20,
        )
        year_menu.grid(row=1, column=1, padx=2, pady=10, sticky=W)
        # Semester
        semester_label = Label(
            current_course_frame,
            bg="white",
            fg="black",
            text="Semester :",
            font=("times new roman", 13, "bold"),
        )
        semester_label.grid(row=1, column=2, padx=40, sticky=W)
        self.var_semester.set("Select Semester")
        semester_menu = OptionMenu(
            current_course_frame,
            self.var_semester,
            "Select Semester",
            "1st",
            "2nd",
            "3rd",
            "4th",
            "5th",
            "6th",
            "7th",
            "8th",
        )
        semester_menu.config(
            font=("times new roman", 13, "bold"),
            bg="white",
            fg="black",
            activebackground="white",
            activeforeground="black",
            width=20,
        )
        semester_menu.grid(row=1, column=3, padx=2, pady=10, sticky=W)
        # class student Information frame
        class_student_frame = LabelFrame(
            Left_frame,
            bd=2,
            bg="white",
            fg="brown",
            relief=RIDGE,
            text="Class Student Information",
            font=("times new roman", 13, "bold"),
        )
        class_student_frame.place(x=5, y=270, width=705, height=310)
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Custom.TEntry",
            fieldbackground="white",
            foreground="black",
            font=("times new roman", 13, "bold"),
        )
        # Student ID
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="Student ID :",
            font=("times new roman", 13, "bold"),
        ).grid(row=0, column=0, padx=10, pady=5, sticky=W)
        ttk.Entry(
            class_student_frame,
            textvariable=self.var_std_id,
            font=("times new roman", 13, "bold"),
            width=20,
            style="Custom.TEntry",
        ).grid(row=0, column=1, padx=10, pady=5, sticky=W)
        # Student Name
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="Student Name :",
            font=("times new roman", 13, "bold"),
        ).grid(row=0, column=2, padx=30, pady=5, sticky=W)
        ttk.Entry(
            class_student_frame,
            textvariable=self.var_student_name,
            font=("times new roman", 13, "bold"),
            width=20,
            style="Custom.TEntry",
        ).grid(row=0, column=3, padx=10, pady=5, sticky=W)
        # Class Division
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="Class Division :",
            font=("times new roman", 13, "bold"),
        ).grid(row=1, column=0, padx=10, pady=5, sticky=W)
        self.var_div.set("Select Division")
        div_menu = OptionMenu(
            class_student_frame, self.var_div, "Select Division", "A", "B", "C"
        )
        div_menu.config(
            font=("times new roman", 13, "bold"),
            bg="white",
            fg="black",
            activebackground="white",
            activeforeground="black",
            width=15,
        )
        div_menu.grid(row=1, column=1, padx=9, pady=5, sticky=W)
        # Roll No
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="Roll no :",
            font=("times new roman", 13, "bold"),
        ).grid(row=1, column=2, padx=30, pady=5, sticky=W)
        ttk.Entry(
            class_student_frame,
            textvariable=self.var_roll,
            font=("times new roman", 13, "bold"),
            width=20,
            style="Custom.TEntry",
        ).grid(row=1, column=3, padx=10, pady=5, sticky=W)
        # Gender
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="Gender :",
            font=("times new roman", 13, "bold"),
        ).grid(row=2, column=0, padx=10, pady=5, sticky=W)
        self.var_gender.set("Select Gender")
        gender_menu = OptionMenu(
            class_student_frame,
            self.var_gender,
            "Select Gender",
            "Male",
            "Female",
            "Others",
        )
        gender_menu.config(
            font=("times new roman", 13, "bold"),
            bg="white",
            fg="black",
            activebackground="white",
            activeforeground="black",
            width=15,
        )
        gender_menu.grid(row=2, column=1, padx=9, pady=5, sticky=W)
        # DOB
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="DOB :",
            font=("times new roman", 13, "bold"),
        ).grid(row=2, column=2, padx=30, pady=5, sticky=W)
        ttk.Entry(
            class_student_frame,
            textvariable=self.var_dob,
            font=("times new roman", 13, "bold"),
            width=20,
            style="Custom.TEntry",
        ).grid(row=2, column=3, padx=10, pady=5, sticky=W)
        # Email
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="Email :",
            font=("times new roman", 13, "bold"),
        ).grid(row=3, column=0, padx=10, pady=5, sticky=W)
        ttk.Entry(
            class_student_frame,
            textvariable=self.var_email,
            font=("times new roman", 13, "bold"),
            width=20,
            style="Custom.TEntry",
        ).grid(row=3, column=1, padx=10, pady=5, sticky=W)
        # Phone
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="Phone Number :",
            font=("times new roman", 13, "bold"),
        ).grid(row=3, column=2, padx=30, pady=5, sticky=W)
        ttk.Entry(
            class_student_frame,
            textvariable=self.var_phone,
            font=("times new roman", 13, "bold"),
            width=20,
            style="Custom.TEntry",
        ).grid(row=3, column=3, padx=10, pady=5, sticky=W)
        # Address
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="Address :",
            font=("times new roman", 13, "bold"),
        ).grid(row=4, column=0, padx=10, pady=5, sticky=W)
        ttk.Entry(
            class_student_frame,
            textvariable=self.var_address,
            font=("times new roman", 13, "bold"),
            width=20,
            style="Custom.TEntry",
        ).grid(row=4, column=1, padx=10, pady=5, sticky=W)
        # Teacher
        Label(
            class_student_frame,
            bg="white",
            fg="black",
            text="Teacher Name :",
            font=("times new roman", 13, "bold"),
        ).grid(row=4, column=2, padx=30, pady=5, sticky=W)
        ttk.Entry(
            class_student_frame,
            textvariable=self.var_teacher,
            font=("times new roman", 13, "bold"),
            width=20,
            style="Custom.TEntry",
        ).grid(row=4, column=3, padx=10, pady=5, sticky=W)
        # Radio buttons
        ttk.Radiobutton(
            class_student_frame,
            variable=self.var_radio1,
            text="Take Photo Sample",
            value="Yes",
        ).grid(row=7, column=0, padx=10, pady=10)
        ttk.Radiobutton(
            class_student_frame,
            variable=self.var_radio1,
            text="No Photo Sample",
            value="No",
        ).grid(row=7, column=1, padx=10, pady=10)
        # Button style
        style.configure(
            "Blue.TButton",
            font=("Times New Roman", 15, "bold"),
            foreground="white",
            background="blue",
            height=20,
            relief="flat",
            borderwidth=0,
        )
        style.map(
            "Blue.TButton",
            foreground=[("active", "white")],
            background=[("active", "#0000cc")],
        )
        # Buttons row 1
        btn_frame = Frame(class_student_frame, bd=0, relief=RIDGE, bg="white")
        btn_frame.place(x=2, y=210, width=700, height=35)
        ttk.Button(
            btn_frame,
            text="Save",
            command=self.add_data,
            width=20,
            style="Blue.TButton",
        ).grid(row=0, column=0, padx=1)
        ttk.Button(
            btn_frame,
            text="Update",
            command=self.update_data,
            width=20,
            style="Blue.TButton",
        ).grid(row=0, column=1, padx=1)
        ttk.Button(
            btn_frame,
            text="Delete",
            command=self.delete_data,
            width=20,
            style="Blue.TButton",
        ).grid(row=0, column=2, padx=1)
        ttk.Button(
            btn_frame,
            text="Reset",
            command=self.reset_data,
            width=20,
            style="Blue.TButton",
        ).grid(row=0, column=3, padx=1)
        # Buttons row 2
        btn_frame1 = Frame(class_student_frame, bd=0, relief=RIDGE, bg="white")
        btn_frame1.place(x=182, y=250, width=340, height=35)
        ttk.Button(
            btn_frame1,
            text="Take Photo Sample",
            command=self.generate_dataset,
            width=40,
            style="Blue.TButton",
        ).grid(row=1, column=0, padx=1)
        # right label frame
        Right_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            fg="black",
            relief=RIDGE,
            text="Student Details",
            font=("times new roman", 20, "bold"),
        )
        Right_frame.place(x=735, y=10, width=720, height=610)
        img_right = Image.open("images/studentimg2.jpg").resize(
            (710, 130), Image.LANCZOS
        )
        self.photoimg_right = ImageTk.PhotoImage(img_right)
        f_lbl1 = Label(Right_frame, image=self.photoimg_right)
        f_lbl1.place(x=3, y=0, width=710, height=130)
        # Search frame
        Search_frame = LabelFrame(
            Right_frame,
            bd=2,
            bg="white",
            fg="brown",
            relief=RIDGE,
            text="Search ",
            font=("times new roman", 13, "bold"),
        )
        Search_frame.place(x=5, y=140, width=705, height=70)
        Label(
            Search_frame,
            bg="aqua",
            fg="black",
            text="Search By :",
            font=("times new roman", 15, "bold"),
        ).grid(row=0, column=0, padx=10, pady=5, sticky=W)
        self.var_search = StringVar()
        self.var_search.set("Select")
        search_menu = OptionMenu(
            Search_frame, self.var_search, "Select", "Roll no", "Phone no"
        )
        search_menu.config(
            font=("times new roman", 13, "bold"),
            bg="white",
            fg="black",
            activebackground="white",
            activeforeground="black",
            width=15,
        )
        search_menu.grid(row=0, column=1, padx=10, pady=10, sticky=W)
        search_entry = ttk.Entry(
            Search_frame, font=("times new roman", 13, "bold"), width=15
        )
        search_entry.grid(row=0, column=2, padx=20, pady=5, sticky=W)
        ttk.Button(Search_frame, text="Search", width=12, style="Blue.TButton").grid(
            row=0, column=3, padx=4
        )
        ttk.Button(Search_frame, text="ShowAll", width=12, style="Blue.TButton").grid(
            row=0, column=4, padx=4
        )
        # Table frame
        table_frame = LabelFrame(
            Right_frame, bd=2, bg="white", fg="black", relief=RIDGE
        )
        table_frame.place(x=5, y=220, width=705, height=350)
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        self.student_table = ttk.Treeview(
            table_frame,
            column=(
                "dep",
                "subject",
                "year",
                "sem",
                "id",
                "name",
                "div",
                "roll",
                "gender",
                "dob",
                "email",
                "phone",
                "address",
                "teacher",
                "photo",
            ),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        self.student_table.heading("dep", text="Department")
        self.student_table.heading("subject", text="Subject")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("sem", text="Semester")
        self.student_table.heading("id", text="StudentId")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("div", text="Division")
        self.student_table.heading("roll", text="Roll No")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("dob", text="DOB")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("phone", text="Phone")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("teacher", text="Teacher")
        self.student_table.heading("photo", text="PhotoSampleStatus")
        self.student_table["show"] = "headings"
        self.student_table.column("dep", width=100)
        self.student_table.column("subject", width=100)
        self.student_table.column("year", width=100)
        self.student_table.column("sem", width=100)
        self.student_table.column("id", width=100)
        self.student_table.column("name", width=150)
        self.student_table.column("div", width=100)
        self.student_table.column("roll", width=150)
        self.student_table.column("gender", width=100)
        self.student_table.column("dob", width=100)
        self.student_table.column("email", width=200)
        self.student_table.column("phone", width=100)
        self.student_table.column("address", width=100)
        self.student_table.column("teacher", width=100)
        self.student_table.column("photo", width=100)
        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        self.fetch_data()

    # ================== add data =================
    def add_data(self):
        if (
            self.var_dep.get() == "Select Department"
            or self.var_student_name.get() == ""
            or self.var_std_id.get() == ""
        ):
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(
                    host=DB_HOST,
                    user=DB_USER,
                    password=DB_PASSWORD,
                    database=DB_NAME
                )
                my_cursor = conn.cursor()
                my_cursor.execute(
                    "insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_dep.get(),
                        self.var_subject.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_id.get(),
                        self.var_student_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                    ),
                )
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo(
                    "Success",
                    "Student details have been added Successfully",
                    parent=self.root,
                )
            except Exception as es:
                messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)

    # ============== fetch data =================
    def fetch_data(self):
        try:
            conn = mysql.connector.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME
            )
            my_cursor = conn.cursor()
            my_cursor.execute("select * from student")
            data = my_cursor.fetchall()
            if len(data) != 0:
                self.student_table.delete(*self.student_table.get_children())
                for i in data:
                    self.student_table.insert("", END, values=i)
                conn.commit()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)

    # =============== get cursor ================
    def get_cursor(self, event=""):
        cursor_focus = self.student_table.focus()
        content = self.student_table.item(cursor_focus)
        data = content["values"]
        if not data:
            return
        self.var_dep.set(data[0])
        self.var_subject.set(data[1])
        self.var_year.set(data[2])
        self.var_semester.set(data[3])
        self.var_std_id.set(data[4])
        self.var_student_name.set(data[5])
        self.var_div.set(data[6])
        self.var_roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_dob.set(data[9])
        self.var_email.set(data[10])
        self.var_phone.set(data[11])
        self.var_address.set(data[12])
        self.var_teacher.set(data[13])
        self.var_radio1.set(data[14])

    # ================ update data ============
    def update_data(self):
        if (
            self.var_dep.get() == "Select Department"
            or self.var_student_name.get() == ""
            or self.var_std_id.get() == ""
        ):
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                Update = messagebox.askyesno(
                    "Update",
                    "Do you want to update this student details",
                    parent=self.root,
                )
                if Update > 0:
                    conn = mysql.connector.connect(
                        host=DB_HOST,
                        user=DB_USER,
                        password=DB_PASSWORD,
                        database=DB_NAME
                    )
                    my_cursor = conn.cursor()
                    my_cursor.execute(
                        "UPDATE student SET Dep=%s, Subject=%s, Year=%s, Semester=%s, Student_id=%s, Name=%s, Division=%s, Roll=%s, Gender=%s, DOB=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, Photosample=%s WHERE Student_id=%s",
                        (
                            self.var_dep.get(),
                            self.var_subject.get(),
                            self.var_year.get(),
                            self.var_semester.get(),
                            self.var_std_id.get(),
                            self.var_student_name.get(),
                            self.var_div.get(),
                            self.var_roll.get(),
                            self.var_gender.get(),
                            self.var_dob.get(),
                            self.var_email.get(),
                            self.var_phone.get(),
                            self.var_address.get(),
                            self.var_teacher.get(),
                            self.var_radio1.get(),
                            self.var_std_id.get(),
                        ),
                    )
                    conn.commit()
                    self.fetch_data()
                    conn.close()
                    messagebox.showinfo(
                        "Success",
                        "Student details successfully updated",
                        parent=self.root,
                    )
                else:
                    return
            except Exception as es:
                messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)

    # =============== delete data ================
    def delete_data(self):
        if self.var_std_id.get() == "":
            messagebox.showerror(
                "Error", "Student ID must be required", parent=self.root
            )
        else:
            try:
                Delete = messagebox.askyesno(
                    "Student Delete Page",
                    "Do you want to delete this student",
                    parent=self.root,
                )
                if Delete > 0:
                    student_id = self.var_std_id.get()

                    conn = mysql.connector.connect(
                        host=DB_HOST,
                        user=DB_USER,
                        password=DB_PASSWORD,
                        database=DB_NAME
                    )
                    my_cursor = conn.cursor()

                    # Find the student's row index (1-based) to match image filenames
                    my_cursor.execute("SELECT Student_id FROM student")
                    all_ids = [str(row[0]) for row in my_cursor.fetchall()]
                    student_index = (
                        all_ids.index(str(student_id)) + 1
                        if str(student_id) in all_ids else None
                    )

                    # Delete from database
                    my_cursor.execute(
                        "DELETE FROM student WHERE Student_id=%s",
                        (student_id,),
                    )
                    conn.commit()
                    conn.close()

                    # Delete only this student's face images from DATA_DIR
                    if student_index is not None and os.path.exists(DATA_DIR):
                        for img_file in glob.glob(
                            os.path.join(DATA_DIR, f"user.{student_index}.*.jpg")
                        ):
                            os.remove(img_file)

                    # Delete classifiers.pkl so stale recognition is impossible
                    if os.path.exists(PKL_PATH):
                        os.remove(PKL_PATH)

                    self.fetch_data()
                    messagebox.showinfo(
                        "Delete",
                        "Successfully deleted student details",
                        parent=self.root,
                    )
                else:
                    return
            except Exception as es:
                messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)

    # ========== reset data ==============
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_subject.set("Select Subject")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_student_name.set("")
        self.var_div.set("Select Division")
        self.var_roll.set("")
        self.var_gender.set("Select Gender")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")

    # ================= Generate dataset =======================
    def generate_dataset(self):
        if (
            self.var_dep.get() == "Select Department"
            or self.var_student_name.get() == ""
            or self.var_std_id.get() == ""
        ):
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
            return
        try:
            import face_recognition as fr_lib
        except ImportError:
            messagebox.showerror(
                "Missing Library",
                "Please install face_recognition:\n\npip install face_recognition",
                parent=self.root,
            )
            return
        try:
            conn = mysql.connector.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME
            )
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM student")
            myresult = my_cursor.fetchall()
            student_count = len(myresult)
            my_cursor.execute(
                "UPDATE student SET Dep=%s, Subject=%s, Year=%s, Semester=%s, Student_id=%s, Name=%s, Division=%s, Roll=%s, Gender=%s, DOB=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, Photosample=%s WHERE Student_id=%s",
                (
                    self.var_dep.get(),
                    self.var_subject.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_std_id.get(),
                    self.var_student_name.get(),
                    self.var_div.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_phone.get(),
                    self.var_address.get(),
                    self.var_teacher.get(),
                    self.var_radio1.get(),
                    self.var_std_id.get(),
                ),
            )
            conn.commit()
            self.fetch_data()
            self.reset_data()
            conn.close()

            os.makedirs(DATA_DIR, exist_ok=True)

            cap = cv2.VideoCapture(0)
            img_id = 0
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                face_locations = fr_lib.face_locations(rgb_frame, model="hog")
                for top, right, bottom, left in face_locations:
                    img_id += 1
                    face_crop = frame[top:bottom, left:right]
                    face_resized = cv2.resize(face_crop, (450, 450))
                    face_gray = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)
                    file_name_path = os.path.join(
                        DATA_DIR, f"user.{student_count}.{img_id}.jpg"
                    )
                    cv2.imwrite(file_name_path, face_gray)
                    cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                    cv2.putText(
                        frame,
                        f"Capturing: {img_id}/150",
                        (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 255, 0),
                        2,
                    )
                cv2.imshow("Capturing Face Samples - Press Enter to stop", frame)
                if cv2.waitKey(1) == 13 or img_id >= 150:
                    break
            cap.release()
            cv2.destroyAllWindows()
            messagebox.showinfo(
                "Result",
                f"Dataset generation completed!\n{img_id} images captured.",
                parent=self.root,
            )
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()