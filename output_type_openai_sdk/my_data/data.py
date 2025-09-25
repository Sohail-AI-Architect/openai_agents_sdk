from dataclasses import dataclass
from pydantic import BaseModel

# class MyDataModel(BaseModel):
#     n1: int
#     n2: int
#     result:int

@dataclass
class MyDataClass:
    n1: int
    n2: int
    result: int
