from pydantic import BaseModel, Field

class Lines(BaseModel):
    code:str

class Stations(BaseModel):
    line_id:str
    number:int
    name:str    