# Face Recognition Attendance System


### 1. Clone Repository

```
git clone <repo-link>
cd Face_reco_attendance
```

### 2. Install Requirements

```
pip install -r requirements.txt
```

and use python 3.11 environment


### 3. Create .env file

Create a `.env` file and add:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=face_recognition
```

### 4. Setup MySQL Database

Run:

```
CREATE DATABASE face_recognition;
```


### 5. Run Project

```
python main.py
```

---

## ⚠️ Notes

* `.env` is not included for security reasons


enter student details and take photo sample

then go to train page click on train 

then go to recognition page and click on Face Recognition then webcam will open and blink you eyes
