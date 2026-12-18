# ex07_speech_to_text.py : 소리를 글자로 받아 적고(STT), LLM 으로 요약하기
# ── 전체 흐름 ──────────────────────────────────────────────
# ① ex06 에서 만든 안내 방송 mp3 를 speech_to_text() 로 받아 적어요
# ② 받아 적은 글자를 지금까지 배운 LLM 에게 주고 "핵심만 정리" 를 시켜요
#    → 녹음 파일 → 글자 → 요약 = 회의록 · 강의 노트 자동 정리의 기본 모양이에요
# (ex06 을 먼저 실행해서 audio/notice_alloy.mp3 가 있어야 해요. 내 녹음 파일로 바꿔도 돼요)
# ────────────────────────────────────────────────────────
from common import get_llm                    # AI 를 만드는 함수
from media_helper import speech_to_text       # 소리 → 글 도우미

text = speech_to_text("audio/notice_alloy.mp3")   # ① 받아 적기
print("받아 적은 글:", text)

llm = get_llm(temperature=0)                  # ② 요약하기
summary = llm.invoke("다음 안내 방송을 '언제 · 무엇을 · 어디서' 세 줄로 정리해 줘.\n" + text)
print("정리:")
print(summary.content)
