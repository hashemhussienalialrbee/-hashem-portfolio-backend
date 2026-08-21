from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/api", tags=["singletons"])


def _get_or_create(db: Session, model):
    obj = db.query(model).first()
    if not obj:
        obj = model()
        db.add(obj)
        db.commit()
        db.refresh(obj)
    return obj


@router.get("/profile", response_model=schemas.ProfileRead)
def get_profile(db: Session = Depends(get_db)):
    return _get_or_create(db, models.Profile)


@router.put("/profile", response_model=schemas.ProfileRead, dependencies=[Depends(auth.get_current_admin)])
def update_profile(payload: schemas.ProfileUpdate, db: Session = Depends(get_db)):
    obj = _get_or_create(db, models.Profile)
    for key, value in payload.model_dump().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/contact", response_model=schemas.ContactInfoRead)
def get_contact(db: Session = Depends(get_db)):
    return _get_or_create(db, models.ContactInfo)


@router.put("/contact", response_model=schemas.ContactInfoRead, dependencies=[Depends(auth.get_current_admin)])
def update_contact(payload: schemas.ContactInfoUpdate, db: Session = Depends(get_db)):
    obj = _get_or_create(db, models.ContactInfo)
    for key, value in payload.model_dump().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj
