from pydantic import BaseModel, Field

class Lines(BaseModel):
    code:str

class Stations(BaseModel):
    line_id:str
    number:int
    name:str


class GetStationsRequest(BaseModel):
    line_code: str = Field(min_length=1, max_length=10, pattern=r"\S")


class StationOption(BaseModel):
    id: int
    number: int


class GetStationsResponse(BaseModel):
    stations: list[StationOption]
