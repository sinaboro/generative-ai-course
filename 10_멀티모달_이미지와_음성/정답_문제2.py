# 정답_문제2.py : 말로 묻고 말로 답하는 음성 비서 한 바퀴 (TTS → STT → LLM → TTS)
# ── 전체 흐름 ──────────────────────────────────────────────
# ① (마이크 대신) 질문 글자를 소리로 만들어 audio/question.mp3 로 저장해요
# ② 그 소리를 받아 적어요 → 사람이 말한 것을 듣는 단계
# ③ 받아 적은 질문을 LLM 에게 주고 짧게 답하게 해요
# ④ 답을 다시 소리로 만들어 audio/answer.mp3 로 저장해요 → 더블클릭해 들어 보세요
# ────────────────────────────────────────────────────────
from common import get_llm                    # AI 를 만드는 함수
from media_helper import speech_to_text, text_to_speech   # 글 ↔ 소리 도우미

# (마이크로 녹음하는 대신) 사람이 말할 질문을 글자로 준비해요
question_text = "점심 먹고 졸릴 때 할 수 있는 간단한 스트레칭을 알려 줘."
text_to_speech(question_text, "audio/question.mp3")        # ① 질문 소리 만들기
heard = speech_to_text("audio/question.mp3")               # ② 듣기 (받아 적기)
print("들은 질문:", heard)

llm = get_llm(temperature=0.3, max_tokens=200)   # 소리로 읽을 답이라 짧게
answer = llm.invoke("소리로 읽어 줄 답이야. 두 문장으로, 목록 기호 없이 말하듯이 답해.\n질문: " + heard)   # ③
print("AI 답:", answer.content)

text_to_speech(answer.content, "audio/answer.mp3", voice="nova")   # ④ 답을 소리로
print("audio/answer.mp3 를 더블클릭해서 들어 보세요.")
