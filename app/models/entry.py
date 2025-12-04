from sqlalchemy import Column, Integer, String, Float, Date, DateTime
from sqlalchemy.sql import func
from app.db import Base


class Entry(Base):
    __tablename__ = "entries"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String, nullable=False)
    emotion = Column(String, nullable=False)
    
    # 물감 위치 및 크기 (랜덤 생성)
    x = Column(Float, nullable=False)  # 0~100 (%)
    y = Column(Float, nullable=False)  # 0~100 (%)
    size = Column(Float, nullable=False)  # 물감 크기
    
    date = Column(Date, nullable=False)  # 캔버스 날짜
    created_at = Column(DateTime, server_default=func.now())
