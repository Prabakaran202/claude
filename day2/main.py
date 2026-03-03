

#nester pydandict


from fastapi import FastAPI

from pydantic import BaseModel,Field

from typing import Optional,List



app=FastAPI()

menberadd:dict={}
#inner class

class Addreass(BaseModel):
    city:str =Field(min_length=4)
    pincode:int=Field(ge=100000,le=999999)
    state:str=Field(min_length=3)

#outer class

class Member(BaseModel):
    name:str=Field(min_length=3)
    age:int=Field(ge=18)
    addreass:Addreass


@app.post("/member")
def addMember(member:Member):
    menberadd.update(member.model_dump())
    return {"name":member.name,"address":member.addreass}