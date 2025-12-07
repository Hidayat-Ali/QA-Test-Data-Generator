from typing import List, Any,Literal
from pydantic import BaseModel

class GenerateRequest(BaseModel):
    dataset_type: Literal['user','order']
    count:int

class GenerateResponse(BaseModel):
    dataset_type: Literal['user','order']
    count: int
    data: List[Any]

class UserRecord(BaseModel):
    id : int
    name: str
    email: str

class OrderRecord(BaseModel):
    id : int
    user_id: int
    amount: float

