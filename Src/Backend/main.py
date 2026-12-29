import os
from dotenv import load_dotenv
from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from Src.Backend.Database.MySql import MySqlDatabase
from Src.Backend.Schemas.shemas import Lines, Stations, GetStationsRequest, GetStationsResponse
 
load_dotenv()

data_base = MySqlDatabase(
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
    with data_base.new_connection() as my_sql_connect:
        return_code = data_base.AddLine(my_sql_connect,Line_In.code)
        if(return_code == -1):
            raise HTTPException(status_code=409,detail=f"{Line_In.code} Už existuje.")
        my_sql_connect.commit()
        return {"message": f"{Line_In.code} Úspešne pridaná."}

@app.post("/DeleteLine",status_code=200)
async def Delete_Item(Line_In:Lines):
    with data_base.new_connection() as my_sql_connect:
        return_code = data_base.Delete_Line(my_sql_connect,Line_In.code)
        if(return_code == -1):
            raise HTTPException(status_code=404,detail=f"{Line_In.code} Neexistuje.")
        my_sql_connect.commit()
        return{"message": f"{Line_In.code} Úspešne odstránená."}

@app.get("/GetLines")
async def Get_Lines():
    with data_base.new_connection() as my_sql_connect:
        line_list = data_base.GetLines(my_sql_connect)
        return{"lines": line_list}    

@app.post("/AddStation",status_code=201)
async def Add_Station(StationsIn:Stations):
    if Stations is None:
        raise HTTPException(status_code= 404,detail=f"{StationsIn.line_id} Linka neexistuje.")
    with data_base.new_connection() as my_sql_connect:
        line_id = data_base.Get_Lines_ID(my_sql_connect,StationsIn.line_id)
        if line_id is None:
            raise HTTPException(status_code= 404,detail=f"{StationsIn.line_id} Linka neexistuje.")
        return_code = data_base.Add_Postions(my_sql_connect,line_id,StationsIn.number,StationsIn.name)
        if(return_code == -1):
            raise HTTPException(status_code=409,detail= f"{StationsIn.number} Už existuje.")
        my_sql_connect.commit()
        return {"message" : f"{StationsIn.number} Úspešne pridaná."}


@app.get("/GetStations", response_model=GetStationsResponse)
def Get_Stations(request: GetStationsRequest = Query()):
    with data_base.new_connection() as my_sql_connect:
        stations = data_base.GetStations(my_sql_connect,request.line_code)
        return {"stations": stations}

@app.post("/ChangeStationName",status_code= 200)
async def Change_Station_Name(stations_in:Stations):
    if Stations is None:
        raise HTTPException(status_code= 404,detail=f"{stations_in.line_id} Linka neexistuje.")
    with data_base.new_connection() as my_sql_connect:
            line_id = data_base.Get_Lines_ID(my_sql_connect,stations_in.line_id)
            if line_id is None:
                raise HTTPException(status_code= 404,detail=f"{stations_in.line_id} Linka neexistuje.")
            return_code = data_base.ChangeStationName   (my_sql_connect,line_id,stations_in.number,stations_in.name)
            if(return_code == -1):
                raise HTTPException(status_code=409,detail= f"{stations_in.number} Už existuje.")
            my_sql_connect.commit()
            return {"message" : f"{stations_in.number} Úspešne zmenená."}