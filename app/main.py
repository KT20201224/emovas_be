from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from app.db import engine, Base
from app.routers import entries, canvas
from app.services.websocket import manager

# DB 테이블 생성
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Emovas API",
    description="감정 캔버스 커뮤니티 API",
    version="0.1.0"
)

# CORS 설정 (프론트엔드 연동용)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite 기본 포트
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(entries.router)
app.include_router(canvas.router)


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket 연결 엔드포인트"""
    await manager.connect(websocket)
    try:
        while True:
            # 클라이언트로부터 메시지 대기 (연결 유지용)
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)


@app.get("/")
def root():
    return {"message": "Emovas API", "status": "running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
