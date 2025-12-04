# Emovas - 감정 캔버스

하루 동안의 감정을 색으로 표현하는 커뮤니티 캔버스

## 기능

- 텍스트를 작성하면 LLM이 감정을 분석
- 분석된 감정에 해당하는 색상이 캔버스에 물감처럼 떨어짐
- 커뮤니티의 하루 감정이 캔버스에 시각화됨
- 과거 날짜의 캔버스 아카이브 조회

## 감정 팔레트

| 감정 | 색상 |
|------|------|
| 기쁨 | #FFD93D |
| 설렘 | #FF8C42 |
| 평온 | #6BC5E8 |
| 사랑 | #FF6B9D |
| 슬픔 | #4A7BA7 |
| 불안 | #9B72AA |
| 분노 | #E85A4F |
| 피로 | #8D9196 |

## 기술 스택

- Frontend: React + Tailwind CSS
- Backend: FastAPI
- Database: SQLite
- LLM: OpenAI API

## 실행 방법

### 백엔드

```bash
cd backend

# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 패키지 설치
pip install -r requirements.txt

# 환경변수 설정
cp .env.example .env
# .env 파일에 OPENAI_API_KEY 입력

# 서버 실행
uvicorn app.main:app --reload
```

### 프론트엔드

```bash
cd frontend

# 패키지 설치
npm install

# 개발 서버 실행
npm run dev
```

## API 엔드포인트

- `POST /entries/` - 새 글 작성 (감정 분석 포함)
- `GET /entries/today` - 오늘 엔트리 조회
- `GET /canvas/{date}` - 특정 날짜 캔버스 조회
- `GET /canvas/` - 캔버스가 있는 날짜 목록 조회
