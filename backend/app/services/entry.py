# make function for get entry by id
# make a function to give list of all entries in a folder
# make a new entry 
from fastapi import HTTPException

from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.folder import Folder
from app.models.entries import Entry
from app.schemas.entries import EntryCreate


def give_entries(db:Session , folder_id)-> Entry:
    search=db.get(Folder,folder_id)

    if not search :
        raise HTTPException(
            status_code=404,
            detail="Error not found"
        )

    statement=(
        select(Entry).where(Entry.folder_id==folder_id).order_by(Entry.created_at.desc())

    )

    return list(db.scalars(statement).all())

def get_entry_by_id(db:Session , entry_id:int)->Entry:
    entry=db.get(Entry , entry_id)

    if not entry:
        raise HTTPException(status_code=404,detail="Entry not found")

    return entry

def create_entry_in_folder(db:Session,folder_id:int, data:EntryCreate)->Entry:
    # i have to add the feature that the if there is already a 
    # entry with the same title we tell the user the same entry exist

# use the entry class and give it the info from data
# add it to db and commit and refresh
    folder=db.get(Folder, folder_id)

    if not folder:
        raise HTTPException(status_code=404, detail="folder not found for Entry creation")

    entry= Entry(
        folder_id=folder_id,
        title=data.title,
        content=data.content,
    )

    db.add(entry)
    db.commit()
    db.refresh(entry)

    return entry
    
