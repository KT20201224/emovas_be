from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from pydantic import BaseModel
from datetime import date
from typing import List

from app.db import get_db
from app.models.entry import Entry

router = APIRouter(prefix="/canvas", tags=["canvas"])


class DropData(BaseModel):
    id: int
    emotion: str
    x: float
    y: float
    size: float

    class Config:
        from_attributes = True


class CanvasResponse(BaseModel):
    date: date
    drops: List[DropData]
    count: int


class AvailableDate(BaseModel):
    date: date
    count: int


@router.get("/{canvas_date}", response_model=CanvasResponse)
def get_canvas(canvas_date: date, db: Session = Depends(get_db)):
    """특정 날짜의 캔버스 데이터 조회"""
    
    entries = db.query(Entry).filter(Entry.date == canvas_date).all()
    
    drops = [
        DropData(
            id=e.id,
            emotion=e.emotion,
            x=e.x,
            y=e.y,
            size=e.size
        )
        for e in entries
    ]
    
    return CanvasResponse(
        date=canvas_date,
        drops=drops,
        count=len(drops)
    )


@router.get("/", response_model=List[AvailableDate])
def get_available_dates(db: Session = Depends(get_db)):
    """캔버스가 있는 날짜 목록 조회 (아카이브용)"""
    
    results = (
        db.query(Entry.date, func.count(Entry.id).label("count"))
        .group_by(Entry.date)
        .order_by(Entry.date.desc())
        .all()
    )
    
    return [AvailableDate(date=r.date, count=r.count) for r in results]
