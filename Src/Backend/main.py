import os
from dotenv import load_dotenv
from fastapi import FastAPI, Query, HTTPException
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
        raise HTTPException(status_code=422,detail="Zlý formát linky(Príklad: SAB-20)")
    My_Sql_Connect = Data_Base.connect()
    Return_Code = Data_Base.AddLine(Line_In.code)
    if(Return_Code == -1):
        raise HTTPException(status_code=422,detail=f"{Line_In.code} Už existuje.")
    raise HTTPException(status_code= 200,detail= f"{Line_In.code} Úspešne pridaná.")

@app.post("/DeleteLine",status_code=201)
async def Delete_Item(Line_In:Lines):
    My_Sql_Connect = Data_Base.connect()
    Return_Code = Data_Base.Delete_Line(Line_In.code)
    if(Return_Code == -1):
        raise HTTPException(status_code=404,detail=f"{Line_In.code} Neexistuje.")
    raise HTTPException(status_code=201,detail=f"{Line_In.code} Úspešne odstránená.")

@app.get("/GetLines")
async def Get_Lines():
    My_Sql_Connect = Data_Base.connect()
    Lines_List = Data_Base.GetLines()
    raise HTTPException(status_code=200,detail={"lines" : Lines_List})    

@app.post("/AddStation",status_code=201)
async def Add_Station(StationsIn:Stations):
    My_Sql_Connect = Data_Base.connect()
    if not Data_Base.Is_Line_Exists(StationsIn.line_id):
        raise HTTPException(status_code= 404,detail=f"{StationsIn.line_id} Linka neexistuje.")
    
    Line_ID = int(Data_Base.Get_Lines_ID(StationsIn.line_id))
    Data_Base.connect()
    Return_Code = Data_Base.Add_Postions(Line_ID,StationsIn.number,StationsIn.name)
    if(Return_Code == -1):
        raise HTTPException(status_code=422,detail= f"{StationsIn.number} Už existuje.")
    raise HTTPException(status_code=201,detail=f"{StationsIn.number} Úspešne pridaná.")


@app.get("/GetStations", response_model=GetStationsResponse)
def Get_Stations(request: GetStationsRequest = Query()):
    stations = Data_Base.GetStations(request.line_code)

    raise HTTPException(status_code= 200,detail={"stations": stations})
