from fastapi import Depends  , APIRouter  , status
from sqlalchemy.orm import  Session
from app.schemas.entries import EntryCreate , EntryResponse
from app.db.session import get_db
from app.services.entry import give_entries  , create_entry_in_folder



router=APIRouter(
    prefix="/folders/{folder_id}/entries",
    tags=["entries"]
)

@router.get("",response_model=list[EntryResponse])
def get_entries(folder_id :int,db:Session=Depends(get_db)):
    return give_entries(db, folder_id)

@router.post("" , response_model=EntryCreate, status_code=status.HTTP_201_CREATED)
def create_entry(entry_data:EntryCreate,folder_id:int,db:Session=Depends(get_db), ):
    return create_entry_in_folder(db=db, folder_id=folder_id,data=entry_data )
