from fastapi import APIRouter , status , Depends
from app.schemas.folder import FolderCreate , FolderResponse
from app.services.folder import get_folders , check_folder_by_id , create_folder
from app.db.session import get_db
from sqlalchemy.orm import Session

router=APIRouter(
    prefix="/folder",
    tags=["folder"]
)

@router.get("", response_model=list[FolderResponse])
def get_folder(db:Session=Depends(get_db)):
    return get_folders(db)

@router.post("", response_model=FolderResponse, status_code=status.HTTP_201_CREATED)
def make_folder(folder:FolderCreate , db:Session=Depends(get_db)) :
    return create_folder(db,folder)


@router.get("/{folder_id}", response_model=FolderResponse)
def get_folder_id__by(folder_id:int, db:Session=Depends(get_db))->FolderResponse:
    return check_folder_by_id(db, folder_id)

