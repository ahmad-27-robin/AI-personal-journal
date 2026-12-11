# make a list of dicts 
# return it all 
# validate one wiht id 
# create one 
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.schemas.folder import FolderCreate
from app.models.folder import Folder
from sqlalchemy import select

# folders : list[dict]= [
#     {
#         "id":1,
#         "name":"my personal one",
#         "color": "#2563EB"
#     }
# ]

def get_folders(db:Session)-> list[Folder]:
    statement= select(Folder).order_by(Folder.id)
    return list(db.scalars(statement).all())

def check_folder_by_id(db:Session,id : int)-> Folder:
    folder= db.get(Folder , id)
    if folder is None:
        raise  HTTPException(status_code=404 , detail="folder not found")
    return folder


def create_folder(db:Session ,folder:FolderCreate)-> Folder:
    new_folder=Folder(
        name=folder.name,
        color=folder.color,
    )
    db.add(new_folder)
    db.commit()
    db.refresh(new_folder)

    return new_folder




