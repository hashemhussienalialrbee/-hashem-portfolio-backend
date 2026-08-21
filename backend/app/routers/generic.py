from typing import Type
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import asc

from ..database import get_db
from ..auth import get_current_admin


def make_crud_router(
    *,
    model,
    create_schema,
    read_schema,
    prefix: str,
    tag: str,
) -> APIRouter:
    router = APIRouter(prefix=prefix, tags=[tag])

    @router.get("/", response_model=list[read_schema])
    def list_items(db: Session = Depends(get_db)):
        return db.query(model).order_by(asc(model.order), asc(model.id)).all()

    @router.post("/", response_model=read_schema, dependencies=[Depends(get_current_admin)])
    def create_item(payload: create_schema, db: Session = Depends(get_db)):
        item = model(**payload.model_dump())
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    @router.put("/{item_id}", response_model=read_schema, dependencies=[Depends(get_current_admin)])
    def update_item(item_id: int, payload: create_schema, db: Session = Depends(get_db)):
        item = db.query(model).filter(model.id == item_id).first()
        if not item:
            raise HTTPException(status_code=404, detail="غير موجود")
        for key, value in payload.model_dump().items():
            setattr(item, key, value)
        db.commit()
        db.refresh(item)
        return item

    @router.delete("/{item_id}", dependencies=[Depends(get_current_admin)])
    def delete_item(item_id: int, db: Session = Depends(get_db)):
        item = db.query(model).filter(model.id == item_id).first()
        if not item:
            raise HTTPException(status_code=404, detail="غير موجود")
        db.delete(item)
        db.commit()
        return {"ok": True}

    return router
