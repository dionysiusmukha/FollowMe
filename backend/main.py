import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic.types import PastDate

from DatabaseManager import DatabaseManager
from User import User

load_dotenv(Path(__file__).resolve().parent / ".env")


app = FastAPI()


db_name = os.environ["DB_NAME"]
db_user = os.environ["DB_USER"]
db_password = os.environ["DB_PASSWORD"]


c1 = DatabaseManager(db_name, db_user, db_password)


for user in c1.read_all():
    print(user)


@app.get("/")
def get_index():
    return {"Hello": "World"}
