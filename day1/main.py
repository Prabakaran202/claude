from fastapi import FastAPI
from pydantic import BaseModel,Field
from typing import Dict,List,Optional
app = FastAPI()


class Stutans(BaseModel):
    name:str=Field(min_length=3,max_length=20)
    age:int=Field(ge=10,le=20)
    great : str
    email:Optional[str]=None

#temberay database
stutansdatas:dict={}
@app.post("/New_stutand")

def Add_Member(New_stutand:Stutans):
    stutansdatas.update(New_stutand.model_dump())
    if 18 <= New_stutand.age:
        return {"msg ":"senior stutant","stutand":stutansdatas}
    else:
        return {"msg":" junior stutant","stutand":stutansdatas}
    
    return {"msg":stutansdatas}


