# database.py

import mysql.connector
from mysql.connector import Error
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME


def create_server_connection():
    """Connect to MySQL server"""
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD
        )
        return conn
    except Error as e:
        print("MySQL connection error:", e)
        return None


def create_database():
    """Create database if it does not exist"""
    conn = create_server_connection()

    if conn is None:
        return

    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    conn.commit()
    conn.close()


def create_tables():
    """Create student table if it does not exist"""

    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS student(
            Dep VARCHAR(50),
            Subject VARCHAR(50),
            Year VARCHAR(20),
            Semester VARCHAR(20),
            Student_id VARCHAR(20) PRIMARY KEY,
            Name VARCHAR(100),
            Division VARCHAR(20),
            Roll VARCHAR(20),
            Gender VARCHAR(20),
            DOB VARCHAR(30),
            Email VARCHAR(100),
            Phone VARCHAR(20),
            Address VARCHAR(255),
            Teacher VARCHAR(100),
            Photosample VARCHAR(10)
        )
        """)

        conn.commit()
        conn.close()

    except Error as e:
        print("Table creation error:", e)


def setup_database():
    """Run database setup"""
    create_database()
    create_tables()