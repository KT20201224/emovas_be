from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

EMOTION_LIST = ["joy", "excitement", "peace", "love", "sadness", "anxiety", "anger", "fatigue"]


async def analyze_emotion(text: str) -> str:
    """텍스트를 분석해서 감정 라벨을 리턴"""
    
    prompt = f"""다음 텍스트에서 느껴지는 주된 감정을 분석해주세요.
반드시 아래 8개 감정 중 하나만 영어로 답해주세요:

- joy (기쁨)
- excitement (설렘)
- peace (평온)
- love (사랑)
- sadness (슬픔)
- anxiety (불안)
- anger (분노)
- fatigue (피로)

텍스트: {text}

감정:"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "당신은 텍스트에서 감정을 분석하는 전문가입니다. 반드시 주어진 8개 감정 중 하나만 영어 단어로 답하세요."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=10,
        temperature=0
    )
    
    emotion = response.choices[0].message.content.strip().lower()
    
    # 유효한 감정인지 확인
    if emotion not in EMOTION_LIST:
        emotion = "peace"  # 기본값
    
    return emotion
