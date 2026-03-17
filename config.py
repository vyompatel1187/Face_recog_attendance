import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")


PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
PKL_PATH    = os.path.join(PROJECT_DIR, "classifiers.pkl")
DATA_DIR    = os.path.join(PROJECT_DIR, "data")
