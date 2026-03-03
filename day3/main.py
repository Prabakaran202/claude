from fastapi import FastAPI
from pydantic import BaseModel,Field

from typing import Optional,List



#creat shemase
#nest
class Addrasse(BaseModel):
    city:str=Field(min_length=3)
    pincode:str =Field(min_length=6)
    status:str =Field(min_length=3)

class Stutand(BaseModel):
    id:int
    name:str =Field(min_length=3)
    age:int=Field(ge=18)
    addrass:Addrasse


#creat database
Stutandsdatas:List[dict]=[{"id": 1, "name": "Praba", "age": 16, "grade": "A", "address": {"city": "Chennai", "pincode": "600001", "state": "TamilNadu"}},
    {"id": 2, "name": "Kumar", "age": 17, "grade": "B", "address": {"city": "Madurai", "pincode": "625001", "state": "TamilNadu"}},
    {"id": 3, "name": "Ravi", "age": 15, "grade": "A", "address": {"city": "Coimbatore", "pincode": "641001", "state": "TamilNadu"}},
    {"id": 4, "name": "Divya", "age": 18, "grade": "C", "address": {"city": "Salem", "pincode": "636001", "state": "TamilNadu"}},
    {"id": 5, "name": "Meena", "age": 14, "grade": "B", "address": {"city": "Trichy", "pincode": "620001", "state": "TamilNadu"}}
]

#creat routes

app =FastAPI()

#creat stutands datas

@app.post("/new_stutands")
def create_stutands(stutand:Stutand):
    Stutandsdatas.append(stutand.model_dump())
    return {"msg":"stutand created successfully","stutand":stutand}

   
#get all datas

@app.get("/stutands_datas")
def get_all_stutands():
    return {"msg":"all stutands data","stutands":Stutandsdatas}


#get data in one stutand

@app.get("/new_stutands/stutands_datas/{stu_id}")
def find_the_stutand(stu_id:int):
    for stu in Stutandsdatas:
        if stu["id"]==stu_id:
            return {"msg":"find your stutand","stutan":stu}
        return {"msg":"not found"}