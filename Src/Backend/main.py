from fastapi import FastAPI
from dotenv import load_dotenv
import os
from Src.Backend.Database.MySql import MySqlDatabase

load_dotenv()

DataBase = MySqlDatabase(os.environ["DB_HOST"],os.environ["DB_PORT"],os.environ["DB_USER"],
                         os.environ["DB_PASSWORD"],os.environ["DB_NAME"]) 
DataBase.connect()

app = FastAPI()



@app.get("/hello")
async def root():
    return{"message":os.environ["DB_USER"]}