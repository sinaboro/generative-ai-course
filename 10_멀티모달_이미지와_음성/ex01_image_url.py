# ex01_image_url.py : AI 에게 인터넷 사진 보여 주고 묻기 (사진 + 글자를 한 메시지로)
# ── 전체 흐름 ──────────────────────────────────────────────
# ① 메시지 내용(content)을 글자 하나가 아니라 "조각 목록" 으로 만들어요
#    [ {글자 조각: 질문}, {사진 조각: 사진 주소} ]
# ② 그 메시지를 지금까지처럼 invoke 로 보내면 → AI 가 사진을 보고 글로 답해요
# ────────────────────────────────────────────────────────
from langchain_core.messages import HumanMessage   # 사람이 보내는 메시지

from common import get_llm                    # AI 를 만드는 함수

llm = get_llm(temperature=0)                  # 사진을 볼 수 있는 모델 (gpt-4o-mini 는 사진도 봐요)
photo_url = "https://ultralytics.com/images/bus.jpg"   # Part 11 YOLO 예제와 같은 거리 사진

message = HumanMessage(content=[              # ① 글자 조각 + 사진 조각
    {"type": "text", "text": "이 사진에 무엇이 보이는지 세 문장으로 설명해 줘."},   # 질문 글자
    {"type": "image_url", "image_url": {"url": photo_url}},                         # 사진 주소
])

answer = llm.invoke([message])                # ② 보내는 방법은 지금까지와 똑같아요
print(answer.content)                         # AI 가 사진을 보고 쓴 설명
