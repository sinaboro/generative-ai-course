# ex08_photo_chat_web.py : 사진을 올리고 질문하는 웹 앱 (Part 05 웹 앱 + 이번 Part 의 사진 보내기)
# 실행 후 브라우저에서: http://127.0.0.1:8000  (이 폴더에서 실행해야 static 폴더를 찾아요)
# ── 전체 흐름 ──────────────────────────────────────────────
# ① 브라우저가 "/" 에 오면 → 화면(static/ex08_photo.html)을 보내 줘요
# ② 화면에서 사진을 고르고 [물어보기] → JavaScript 가 사진을 data URL 글자로 바꿔
#    {"question": 질문, "image": 사진글자} 를 POST /ask 로 보내요
# ③ 서버는 질문 + 사진을 한 메시지로 묶어 AI 에게 보내고 {"answer": …} 로 돌려줘요
# ────────────────────────────────────────────────────────
import uvicorn                                # 서버 실행 프로그램
from fastapi import FastAPI                   # 웹 서버 도구
from fastapi.responses import FileResponse    # 파일(HTML)을 그대로 보내 주는 도구
from langchain_core.messages import HumanMessage, SystemMessage   # 메시지 종류
from pydantic import BaseModel                # 받을 데이터 모양

from common import get_llm                    # AI 를 만드는 함수

app = FastAPI()                               # 웹 서버(앱) 만들기
llm = get_llm(temperature=0.3)                # 사진을 볼 AI
# 모든 질문 앞에 붙일 규칙: 먼저 사진을 자세히 보고 답하게, 사진에 없는 정보만 "알 수 없어요"
rule = SystemMessage("너는 사진을 보고 설명해 주는 친절한 도우미야. 먼저 사진을 자세히 살펴보고 "
                     "보이는 것을 근거로 세 문장 이내로 답해. 사진에 전혀 나오지 않는 정보(가격 · 날짜 등)를 "
                     "물으면 그것만 '사진으로는 알 수 없어요' 라고 해.")


class AskRequest(BaseModel):                  # 화면이 보내는 데이터 모양
    question: str                             # 질문 글자
    image: str                                # 사진을 바꾼 data URL 글자 ("data:image/...;base64,...")


@app.get("/")                                 # ① 화면 보내기
def home():
    return FileResponse("static/ex08_photo.html")   # HTML 파일을 그대로 보내요


@app.post("/ask")                             # ② 화면이 질문 + 사진을 보내는 곳
def ask(request: AskRequest):
    message = HumanMessage(content=[          # ③ 글자 조각 + 사진 조각 (ex01 과 같은 모양)
        {"type": "text", "text": request.question},
        {"type": "image_url", "image_url": {"url": request.image}},   # data URL 도 주소 자리에 그대로 넣어요
    ])
    answer = llm.invoke([rule, message])      # 규칙 + 질문 메시지
    return {"answer": answer.content}


uvicorn.run(app, host="127.0.0.1", port=8000)   # 서버 켜기 (8000 이 쓰는 중이면 8001 로 바꿔요)
