from pydantic import BaseModel , Field , ConfigDict
from datetime import datetime


class FolderCreate(BaseModel):
    name: str= Field(min_length=10 , max_length=100)
    color :str= Field(default="#2563EB",min_length=7, max_length=7)


class FolderResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id : int 
    name : str
    color : str
    created_at: datetime
    