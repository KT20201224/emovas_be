from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import date
import random

from app.db import get_db
from app.models.entry import Entry
from app.services.emotion import analyze_emotion
from app.services.websocket import manager

router = APIRouter(prefix="/entries", tags=["entries"])


class EntryCreate(BaseModel):
    text: str


class EntryResponse(BaseModel):
    id: int
    text: str
    emotion: str
    x: float
    y: float
    size: float
    date: date

    class Config:
        from_attributes = True


@router.post("/", response_model=EntryResponse)
async def create_entry(entry: EntryCreate, db: Session = Depends(get_db)):
    """새 글 작성 - 감정 분석 후 저장"""
    
    # 감정 분석
    emotion = await analyze_emotion(entry.text)
    
    # 랜덤 위치 및 크기 생성
    x = random.uniform(10, 90)
    y = random.uniform(10, 90)
    size = random.uniform(80, 150)
    
    db_entry = Entry(
        text=entry.text,
        emotion=emotion,
        x=x,
        y=y,
        size=size,
        date=date.today()
    )
    
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    
    # WebSocket으로 모든 클라이언트에게 브로드캐스트
    await manager.broadcast({
        "type": "new_drop",
        "data": {
            "id": db_entry.id,
            "emotion": db_entry.emotion,
            "x": db_entry.x,
            "y": db_entry.y,
            "size": db_entry.size,
            "date": str(db_entry.date)
        }
    })
    
    return db_entry


@router.get("/today", response_model=list[EntryResponse])
def get_today_entries(db: Session = Depends(get_db)):
    """오늘 캔버스의 모든 엔트리 조회"""
    
    entries = db.query(Entry).filter(Entry.date == date.today()).all()
    return entries
