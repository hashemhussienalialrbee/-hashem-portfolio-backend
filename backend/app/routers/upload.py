import base64
import os
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File

from .. import auth

router = APIRouter(prefix="/api", tags=["upload"])

ALLOWED_EXTENSIONS = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
                       ".webp": "image/webp", ".gif": "image/gif"}
MAX_FILE_SIZE = 2 * 1024 * 1024  # 2 MB (images are stored inline in the database)


@router.post("/upload")
async def upload_image(
    file: UploadFile = File(...),
    _admin=Depends(auth.get_current_admin),
):
    ext = os.path.splitext(file.filename or "")[1].lower()
    mime = ALLOWED_EXTENSIONS.get(ext)
    if not mime:
        raise HTTPException(status_code=400, detail="Only image files are allowed (png, jpg, jpeg, webp, gif).")

    contents = await file.read()
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="Image is too large (max 2MB). Please compress it first.")

    encoded = base64.b64encode(contents).decode("ascii")
    data_url = f"data:{mime};base64,{encoded}"

    # Stored directly in the database as a data URL — no disk file involved,
    # so it survives free-tier server restarts.
    return {"url": data_url}
