import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Src.Backend.Database.MySql import MySqlDatabase

load_dotenv()

DataBase = MySqlDatabase(
    os.environ["DB_HOST"],
    int(os.environ["DB_PORT"]),
    os.environ["DB_USER"],
    os.environ["DB_PASSWORD"],
    os.environ["DB_NAME"],
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # development only
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/hello")
async def hello():
    return {"message": "Hello"}


@app.post("/AddItem")
async def add_item():
    return {"message": "Hallo"}