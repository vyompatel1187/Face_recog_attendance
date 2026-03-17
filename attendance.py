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
import os
import csv
from tkinter import filedialog

mydata = []
current_csv_path = ""


class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1470x956+0+0")
        self.root.title("Face Recognition System")

        # ======== Variables ================
        self.var_atten_id = StringVar()
        self.var_atten_roll = StringVar()
        self.var_atten_name = StringVar()
        self.var_atten_dep = StringVar()
        self.var_atten_time = StringVar()
        self.var_atten_date = StringVar()
        self.var_atten_attendance = StringVar()

        # ✅ Stores the EXACT index in mydata[] of the row the user clicked
        self.selected_row_index = None

        # ============ IMAGES ============
        img = Image.open("images/studentimg1.jpg").resize((735, 100), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        Label(self.root, image=self.photoimg).place(x=0, y=0, width=735, height=100)

        img1 = Image.open("images/faceimg4.jpg").resize((735, 100), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        Label(self.root, image=self.photoimg1).place(x=735, y=0, width=735, height=100)

        img3 = Image.open("images/bgimg1.jpg").resize((1470, 710), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=100, width=1470, height=710)

        # ============ TITLE ============
        Label(
            bg_img,
            text=" ATTENDANCE MANAGEMENT SYSTEM ",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="purple",
        ).place(x=0, y=0, width=1470, height=45)

        main_frame = Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=20, y=55, width=1430, height=630)

        # ============ LEFT FRAME ============
        Left_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            fg="brown",
            relief=RIDGE,
            text="Student Attendance Details",
            font=("times new roman", 20, "bold"),
        )
        Left_frame.place(x=10, y=10, width=690, height=600)

        img_left = Image.open("images/studentimg2.jpg").resize(
            (670, 130), Image.LANCZOS
        )
        self.photoimg_left = ImageTk.PhotoImage(img_left)
        Label(Left_frame, image=self.photoimg_left).place(
            x=7, y=5, width=670, height=130
        )

        lif = Frame(Left_frame, relief=RIDGE, bd=2, bg="white")
        lif.place(x=7, y=145, width=670, height=420)

        # ---- Form fields ----
        def make_label(parent, text, row, col, padx=10, pady=(20, 10)):
            Label(
                parent,
                bg="white",
                fg="black",
                text=text,
                font=("times new roman", 13, "bold"),
            ).grid(row=row, column=col, padx=padx, pady=pady, sticky=W)

        def make_entry(parent, var, row, col, padx=10, pady=(20, 10)):
            ttk.Entry(
                parent, textvariable=var, font=("times new roman", 13, "bold"), width=20
            ).grid(row=row, column=col, padx=padx, pady=pady, sticky=W)

        make_label(lif, "Attendance ID :", 0, 0, pady=(40, 10))
        make_entry(lif, self.var_atten_id, 0, 1, pady=(40, 10))
        make_label(lif, "Roll :", 0, 2, padx=40, pady=(40, 10))
        make_entry(lif, self.var_atten_roll, 0, 3, pady=(40, 10))

        make_label(lif, "Name :", 1, 0)
        make_entry(lif, self.var_atten_name, 1, 1)
        make_label(lif, "Department :", 1, 2, padx=40)
        make_entry(lif, self.var_atten_dep, 1, 3)

        make_label(lif, "Time :", 2, 0)
        make_entry(lif, self.var_atten_time, 2, 1)
        make_label(lif, "Date :", 2, 2, padx=40)
        make_entry(lif, self.var_atten_date, 2, 3)

        make_label(lif, "Attendance Status :", 3, 0)
        self.var_atten_attendance.set("Status")
        atten_menu = OptionMenu(
            lif, self.var_atten_attendance, "Status", "Present", "Absent"
        )
        atten_menu.config(
            font=("times new roman", 13, "bold"),
            bg="white",
            fg="black",
            activebackground="white",
            activeforeground="black",
            width=18,
        )
        atten_menu.grid(row=3, column=1, padx=10, pady=(20, 10), sticky=W)

        # ---- Buttons ----
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Blue.TButton",
            font=("Times New Roman", 15, "bold"),
            foreground="white",
            background="blue",
            relief="flat",
            borderwidth=0,
        )
        style.map(
            "Blue.TButton",
            foreground=[("active", "white")],
            background=[("active", "#0000cc")],
        )

        btn_frame = Frame(lif, bd=0, relief=RIDGE, bg="white")
        btn_frame.place(x=70, y=300, width=535, height=80)

        ttk.Button(
            btn_frame,
            text="Import CSV",
            command=self.importCsv,
            width=30,
            style="Blue.TButton",
        ).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(
            btn_frame,
            text="Export CSV",
            command=self.exportCsv,
            width=30,
            style="Blue.TButton",
        ).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(
            btn_frame,
            text="Update",
            command=self.update_data,
            width=30,
            style="Blue.TButton",
        ).grid(row=1, column=0, padx=5, pady=5)
        ttk.Button(
            btn_frame,
            text="Reset",
            command=self.reset_data,
            width=30,
            style="Blue.TButton",
        ).grid(row=1, column=1, padx=5, pady=5)

        # ============ RIGHT FRAME ============
        Right_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            fg="brown",
            relief=RIDGE,
            text="Attendance Details",
            font=("times new roman", 20, "bold"),
        )
        Right_frame.place(x=720, y=10, width=690, height=600)

        table_frame = Frame(Right_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=5, y=5, width=675, height=560)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.AttendanceReportTable = ttk.Treeview(
            table_frame,
            column=("id", "roll", "name", "department", "time", "date", "attendance"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id", text="Attendance ID")
        self.AttendanceReportTable.heading("roll", text="Roll")
        self.AttendanceReportTable.heading("name", text="Name")
        self.AttendanceReportTable.heading("department", text="Department")
        self.AttendanceReportTable.heading("time", text="Time")
        self.AttendanceReportTable.heading("date", text="Date")
        self.AttendanceReportTable.heading("attendance", text="Attendance")
        self.AttendanceReportTable["show"] = "headings"

        for col in ("id", "roll", "name", "department", "time", "date", "attendance"):
            self.AttendanceReportTable.column(col, width=150, anchor="center")

        self.AttendanceReportTable.pack(fill=BOTH, expand=2)
        self.AttendanceReportTable.bind("<ButtonRelease>", self.get_cursor)

    # ============================================================
    #  FETCH — loads rows into table, tag each row with its index
    # ============================================================
    def fetchData(self, rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for index, row in enumerate(rows):
            # tag = exact position in mydata[] — this is the key to precise updates
            self.AttendanceReportTable.insert("", END, values=row, tags=(str(index),))

    # ============================================================
    #  IMPORT CSV
    # ============================================================
    def importCsv(self):
        global mydata, current_csv_path
        mydata.clear()
        self.selected_row_index = None
        fln = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Open CSV",
            filetypes=(("CSV File", "*.csv"), ("ALL File", "*.*")),
            parent=self.root,
        )
        if not fln:
            return
        current_csv_path = fln
        with open(fln, newline="") as myfile:
            for row in csv.reader(myfile, delimiter=","):
                if row:  # skip blank lines
                    mydata.append(row)
        self.fetchData(mydata)

    # ============================================================
    #  EXPORT CSV
    # ============================================================
    def exportCsv(self):
        try:
            if not mydata:
                messagebox.showerror(
                    "No Data", "No data found to export", parent=self.root
                )
                return
            fln = filedialog.asksaveasfilename(
                initialdir=os.getcwd(),
                title="Save CSV",
                filetypes=(("CSV File", "*.csv"), ("ALL File", "*.*")),
                parent=self.root,
            )
            if not fln:
                return
            with open(fln, mode="w", newline="") as myfile:
                csv.writer(myfile, delimiter=",").writerows(mydata)
            messagebox.showinfo(
                "Data Export",
                f"Data exported to {os.path.basename(fln)} successfully",
                parent=self.root,
            )
        except Exception as e:
            messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)

    # ============================================================
    #  UPDATE — only changes attendance status, keeps original date
    # ============================================================
    def update_data(self):
        global mydata, current_csv_path
        try:
            # Guard 1: user must have clicked a row
            if self.selected_row_index is None:
                messagebox.showerror(
                    "No Selection",
                    "Please click on a row in the table to select a record first.",
                    parent=self.root,
                )
                return

            # Guard 2: must choose Present or Absent
            new_status = self.var_atten_attendance.get()
            if new_status == "Status":
                messagebox.showerror(
                    "No Status",
                    "Please select attendance status: Present or Absent",
                    parent=self.root,
                )
                return

            # Guard 3: CSV must be loaded
            if not current_csv_path:
                messagebox.showerror(
                    "No File",
                    "No CSV file loaded. Please import a CSV first.",
                    parent=self.root,
                )
                return

            idx = self.selected_row_index

            # ✅ KEY RULE:
            #    We ONLY update the attendance status (column index 6).
            #    Every other field — ID, Roll, Name, Department, Time, DATE —
            #    is kept exactly as it was in the original row.
            #    So if this is yesterday's record, the date stays yesterday.
            #    If it is today's record, the date stays today.
            original_row = mydata[idx]  # the exact row the user clicked
            updated_row = list(original_row)  # copy so we don't mutate in place
            updated_row[6] = new_status  # only the status column changes

            mydata[idx] = updated_row

            # Write ALL rows back to the same CSV file
            with open(current_csv_path, mode="w", newline="") as myfile:
                csv.writer(myfile, delimiter=",").writerows(mydata)

            # Refresh the table display
            self.fetchData(mydata)

            # Show which record was updated so user can confirm
            messagebox.showinfo(
                "Updated Successfully",
                f"Attendance updated!\n\n"
                f"  Name   : {original_row[2]}\n"
                f"  Date   : {original_row[5]}\n"
                f"  Status : {new_status}\n\n"
                f"Saved to: {os.path.basename(current_csv_path)}",
                parent=self.root,
            )

            self.selected_row_index = None  # clear selection

        except Exception as e:
            messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)

    # ============================================================
    #  GET CURSOR — fills form fields when a table row is clicked
    # ============================================================
    def get_cursor(self, event=""):
        try:
            cursor_row = self.AttendanceReportTable.focus()
            content = self.AttendanceReportTable.item(cursor_row)
            rows = content["values"]
            tags = content["tags"]

            if rows and len(rows) == 7 and tags:
                # ✅ Save exact mydata index from the tag
                self.selected_row_index = int(tags[0])

                self.var_atten_id.set(rows[0])
                self.var_atten_roll.set(rows[1])
                self.var_atten_name.set(rows[2])
                self.var_atten_dep.set(rows[3])
                self.var_atten_time.set(rows[4])
                self.var_atten_date.set(rows[5])
                self.var_atten_attendance.set(rows[6])
        except Exception:
            pass  # ignore clicks on empty area

    # ============================================================
    #  RESET
    # ============================================================
    def reset_data(self):
        self.selected_row_index = None
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("Status")


if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
