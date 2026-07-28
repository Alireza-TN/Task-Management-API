import os

APP_NAME = "Task Management API"
APP_VERSION = "1.0.0"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "data", "tasks.db")
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100