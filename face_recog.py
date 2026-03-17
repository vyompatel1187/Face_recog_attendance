from tkinter import Tk, Label, Button
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from datetime import datetime
import cv2
import pickle
import numpy as np
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ============= Blink Detection Helpers ======================


def _eye_landmarks(shape, start, end):
    """Extract (x, y) points for one eye from dlib 68-point shape."""
    return [(shape.part(i).x, shape.part(i).y) for i in range(start, end)]


def _eye_aspect_ratio(eye):
    """Compute Eye Aspect Ratio (EAR). Low value = eye closed."""
    A = np.linalg.norm(np.array(eye[1]) - np.array(eye[5]))
    B = np.linalg.norm(np.array(eye[2]) - np.array(eye[4]))
    C = np.linalg.norm(np.array(eye[0]) - np.array(eye[3]))
    return (A + B) / (2.0 * C)


EAR_CLOSE = 0.21
EAR_OPEN = 0.26
BLINKS_NEEDED = 1


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1470x956+0+0")
        self.root.title("Face Recognition System")

        # Title
        title_lbl = Label(
            self.root,
            text=" FACE RECOGNITION ",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="sienna",
        )
        title_lbl.place(x=0, y=0, width=1470, height=45)

        # Image 1
        img_top1 = Image.open("images/facerecignition1.png").resize(
            (740, 800), Image.LANCZOS
        )
        self.photoimg_top1 = ImageTk.PhotoImage(img_top1)
        f_lbl2 = Label(self.root, image=self.photoimg_top1)
        f_lbl2.place(x=0, y=45, width=740, height=800)

        # Image 2
        img_bottom = Image.open("images/facerecognition2.png").resize(
            (740, 800), Image.LANCZOS
        )
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)
        f_lbl3 = Label(self.root, image=self.photoimg_bottom)
        f_lbl3.place(x=740, y=45, width=740, height=800)

        # Button
        bt1_1 = Button(
            f_lbl3,
            text="Face Recognition",
            cursor="hand2",
            command=self.face_recog,
            font=("times new roman", 22, "bold"),
            bg="gold",
            fg="black",
        )
        bt1_1.place(x=275, y=650, width=200, height=50)

    # ============= mark attendance in CSV =======================
    def mark_attendance(self, i, r, n, d):
        csv_path = os.path.join(BASE_DIR, "hmv.csv")

        # create file if not exists
        if not os.path.exists(csv_path):
            with open(csv_path, "w") as f:
                f.write("ID,Roll,Name,Dep,Time,Date,Status")

        now = datetime.now()
        d1 = now.strftime("%d/%m/%Y")
        dtString = now.strftime("%H:%M:%S")

        with open(csv_path, "r+", newline="\n") as f:
            myDataList = f.readlines()

            entry_today = False

            for line in myDataList:
                entry = line.strip().split(",")

                # check if same student already marked today
                if len(entry) >= 6:
                    if entry[0] == str(i) and entry[5] == d1:
                        entry_today = True
                        break

            # if student not marked today → add attendance
            if not entry_today:
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")

    # ============ face recognition ==================
    def face_recog(self):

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
            import dlib
        except ImportError:
            messagebox.showerror(
                "Missing Library",
                "Please install dlib:\n\npip install dlib",
                parent=self.root,
            )
            return

        predictor_path = os.path.join(BASE_DIR, "shape_predictor_68_face_landmarks.dat")
        if not os.path.exists(predictor_path):
            messagebox.showerror(
                "Missing File",
                "Landmark model not found.\n\n"
                "Download shape_predictor_68_face_landmarks.dat and place it in:\n"
                f"{BASE_DIR}",
                parent=self.root,
            )
            return

        dlib_detector = dlib.get_frontal_face_detector()
        dlib_predictor = dlib.shape_predictor(predictor_path)

        LEFT_EYE_START, LEFT_EYE_END = 42, 48
        RIGHT_EYE_START, RIGHT_EYE_END = 36, 42

        blink_state = {}

        try:
            pkl_path = os.path.join(BASE_DIR, "classifiers.pkl")
            with open(pkl_path, "rb") as f:
                data = pickle.load(f)
            known_encodings = data["encodings"]
            known_ids = data["ids"]
        except FileNotFoundError:
            messagebox.showerror(
                "Error",
                "No trained model found.\nPlease train the model first using 'Train Data'.",
                parent=self.root,
            )
            return

        def get_student_info(student_id):
            try:
                conn = mysql.connector.connect(
                    host=DB_HOST,
                    user=DB_USER,
                    password=DB_PASSWORD,
                    database=DB_NAME
                )
                my_cursor = conn.cursor()
                my_cursor.execute(
                    "SELECT Student_id, Roll, Name, Dep FROM student WHERE Student_id=%s",
                    (str(student_id),),
                )
                result = my_cursor.fetchone()
                conn.close()
                return result
            except Exception:
                return None

        video_cap = cv2.VideoCapture(0)
        if not video_cap.isOpened():
            messagebox.showerror("Error", "Could not open webcam.", parent=self.root)
            return

        video_cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        TOLERANCE = 0.40

        DLIB_EVERY_N_FRAMES = 2
        frame_count = 0
        cached_dlib_shapes = {}

        while True:
            ret, frame = video_cap.read()
            if not ret:
                break

            frame_count += 1

            # --- SMOOTH: resize for face_recognition, but keep full frame for display ---
            small_frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
            rgb_small = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

            face_locations = fr_lib.face_locations(rgb_small, model="hog")
            face_encodings = fr_lib.face_encodings(rgb_small, face_locations)

            # --- PERFORMANCE: only run dlib every N frames to reduce lag ---
            if frame_count % DLIB_EVERY_N_FRAMES == 0:
                gray_full = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                dlib_rects = dlib_detector(gray_full, 0)
                cached_dlib_shapes = {}
                for rect in dlib_rects:
                    cx = (rect.left() + rect.right()) // 2
                    cy = (rect.top() + rect.bottom()) // 2
                    cached_dlib_shapes[(cx, cy)] = dlib_predictor(gray_full, rect)

            dlib_shapes = cached_dlib_shapes  # use latest cached landmarks

            for (top, right, bottom, left), face_encoding in zip(
                face_locations, face_encodings
            ):
                top, right, bottom, left = top * 2, right * 2, bottom * 2, left * 2

                distances = fr_lib.face_distance(known_encodings, face_encoding)
                best_idx = np.argmin(distances)
                best_distance = distances[best_idx]

                if best_distance < TOLERANCE:
                    matched_id = known_ids[best_idx]
                    confidence = int((1 - best_distance) * 100)

                    info = get_student_info(matched_id)

                    # -------- blink liveness check --------
                    if matched_id not in blink_state:
                        blink_state[matched_id] = {
                            "eye_closed": False,
                            "blink_count": 0,
                            "verified": False,
                        }

                    state = blink_state[matched_id]

                    if not state["verified"]:
                        face_cx = (left + right) // 2
                        face_cy = (top + bottom) // 2
                        best_shape = None
                        best_dist = float("inf")
                        for (dcx, dcy), shape in dlib_shapes.items():
                            d = abs(dcx - face_cx) + abs(dcy - face_cy)
                            if d < best_dist:
                                best_dist = d
                                best_shape = shape

                        if best_shape is not None:
                            left_eye = _eye_landmarks(
                                best_shape, LEFT_EYE_START, LEFT_EYE_END
                            )
                            right_eye = _eye_landmarks(
                                best_shape, RIGHT_EYE_START, RIGHT_EYE_END
                            )
                            ear = (
                                _eye_aspect_ratio(left_eye)
                                + _eye_aspect_ratio(right_eye)
                            ) / 2.0

                            if ear < EAR_CLOSE:
                                state["eye_closed"] = True

                            elif ear > EAR_OPEN:
                                if state["eye_closed"]:
                                    state["blink_count"] += 1
                                    state["eye_closed"] = False
                                    if state["blink_count"] >= BLINKS_NEEDED:
                                        state["verified"] = True

                        if not state["verified"]:
                            cv2.rectangle(
                                frame, (left, top), (right, bottom), (0, 165, 255), 3
                            )
                            cv2.putText(
                                frame,
                                "Please BLINK to verify",
                                (left, top - 15),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.75,
                                (0, 165, 255),
                                2,
                            )
                            continue

                    if info:
                        sid, roll, name, dep = info
                        cv2.rectangle(
                            frame, (left, top), (right, bottom), (0, 255, 0), 3
                        )
                        cv2.putText(
                            frame,
                            f"ID: {sid}",
                            (left, top - 150),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8,
                            (255, 255, 255),
                            2,
                        )
                        cv2.putText(
                            frame,
                            f"Roll: {roll}",
                            (left, top - 110),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8,
                            (255, 255, 255),
                            2,
                        )
                        cv2.putText(
                            frame,
                            f"Name: {name}",
                            (left, top - 80),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8,
                            (255, 255, 255),
                            2,
                        )
                        cv2.putText(
                            frame,
                            f"Dept: {dep} ({confidence}%)",
                            (left, top - 40),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8,
                            (255, 255, 255),
                            2,
                        )
                        self.mark_attendance(str(sid), str(roll), str(name), str(dep))
                    else:
                        cv2.rectangle(
                            frame, (left, top), (right, bottom), (0, 255, 0), 3
                        )
                        cv2.putText(
                            frame,
                            f"ID:{matched_id} (no DB record)",
                            (left, top - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.7,
                            (0, 200, 255),
                            2,
                        )
                else:
                    cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 3)
                    cv2.putText(
                        frame,
                        "Unknown Face",
                        (left, top - 60),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (255, 255, 255),
                        2,
                    )

            cv2.imshow("Welcome to Face Recognition", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        video_cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
