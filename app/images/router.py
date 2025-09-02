from fastapi import UploadFile, APIRouter
import shutil

from app.tasks.tasks import process_picture

router = APIRouter(
    prefix="/images",
    tags=["Images load"]
)


@router.post("/hotels")
async def add_hotel_image(name: int, file: UploadFile):
    image_path = f"static/images/{name}.webp"
    with open(image_path, "wb+") as f:
        shutil.copyfileobj(file.file, f)
    image_path = "app/" + image_path
    process_picture.delay(image_path)
