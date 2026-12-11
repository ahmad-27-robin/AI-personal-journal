from pydantic import BaseModel ,Field , ConfigDict



class EntryCreate (BaseModel):
    title :str= Field(min_length=1 , max_length=100)
    content : str=Field(min_length=1)


class EntryResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)

    