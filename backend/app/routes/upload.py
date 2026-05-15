from fastapi import APIRouter, UploadFile, File
import shutil

router = APIRouter(prefix="/upload")


@router.post("/")
def upload_dataset(file: UploadFile = File(...)):

    file_location = f"app/data/{file.filename}"

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "Dataset uploaded successfully"
    }