import os
from dotenv import load_dotenv
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from Src.Backend.Database.MySql import MySqlDatabase
from Src.Backend.Schemas.shemas import Lines, Stations, GetStationsRequest, GetStationsResponse
 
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

@app.post("/AddLine",status_code=201)
async def add_item(Line_In:Lines):
    if not("-" in Line_In.code):
        return{"message": "Zlý formát liny(Príklad: SAB-20)"}
    My_Sql_Connect = Data_Base.connect()
    Return_Code = Data_Base.AddLine(Line_In.code)
    if(Return_Code == -1):
        status_code= 422
        return {"message": f"{Line_In.code} Už existuje."}
    return {"message": f"{Line_In.code} Úspešne pridaná."}

@app.post("/DeleteLine",status_code=201)
async def Delete_Item(Line_In:Lines):
    My_Sql_Connect = Data_Base.connect()
    Return_Code = Data_Base.Delete_Line(Line_In.code)
    if(Return_Code == -1):
        status_code= 422
        return {"message": f"{Line_In.code} Neexistuje."}
    return {"message": f"{Line_In.code} Úspešne odstránená."}

@app.get("/GetLines")
async def Get_Lines():
    My_Sql_Connect = Data_Base.connect()
    Lines_List = Data_Base.GetLines()
    return{"lines" : Lines_List}    

@app.post("/AddStation",status_code=201)
async def Add_Station(StationsIn:Stations):
    My_Sql_Connect = Data_Base.connect()
    if not Data_Base.Is_Line_Exists(StationsIn.line_id):
        return {"message": f"{StationsIn.line_id} Linka neexistuje."}
    
    Line_ID = int(Data_Base.Get_Lines_ID(StationsIn.line_id))
    Data_Base.connect()
    Return_Code = Data_Base.Add_Postions(Line_ID,StationsIn.number,StationsIn.name)
    if(Return_Code == -1):
        status_code= 422
        return {"message": f"{StationsIn.number} Už existuje."}
    return {"message": f"{StationsIn.number} Úspešne pridaná."}


@app.get("/GetStations", response_model=GetStationsResponse)
def Get_Stations(request: GetStationsRequest = Query()):
    stations = Data_Base.GetStations(request.line_code)

    # Temporary until GetStations returns rows from MariaDB.
    if stations is None:
        stations = []

    return {"stations": stations}
