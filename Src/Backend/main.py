import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Src.Backend.Database.MySql import MySqlDatabase
from Src.Backend.Schemas.shemas import Lines

load_dotenv()

Data_Base = MySqlDatabase(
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

@app.post("/AddItem",status_code=201)
async def add_item(Line_In:Lines):
    if not("-" in Line_In.code):
        return{"message": "Zlý formát liny(Príklad: SAB-20)"}
    My_Sql_Connect = Data_Base.connect()
    Return_Code = Data_Base.AddLine(Line_In.code)
    if(Return_Code == -1):
        status_code= 422
        return {"message": f"{Line_In.code} Už existuje."}
    return {"message": f"{Line_In.code} Úspešne pridaná."}

@app.post("/DeleteItem",status_code=201)
async def Delete_Item(Line_In:Lines):
    My_Sql_Connect = Data_Base.connect()
    Return_Code = Data_Base.Delete_Line(Line_In.code)
    if(Return_Code == -1):
        status_code= 422
        return {"message": f"{Line_In.code} Neexistuje."}
    return {"message": f"{Line_In.code} Úspešne odstránená."}

@app.get("/GetItem")
async def Get_Item():
    My_Sql_Connect = Data_Base.connect()
    Lines_List = Data_Base.GetLines()
    return{"lines" : Lines_List}    