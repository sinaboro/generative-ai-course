# ex06_text_to_speech.py : 글자를 소리로 — 안내 방송 mp3 만들기 (TTS)
# ── 전체 흐름 ──────────────────────────────────────────────
# ① 읽어 줄 안내문을 글자로 준비해요
# ② text_to_speech() 가 소리 모델에게 보내고, 받은 소리를 mp3 파일로 저장해요
# ③ 목소리(voice)만 바꿔서 한 번 더 만들어 비교해요 → 탐색기에서 두 파일을 더블클릭해 들어 보세요
# ────────────────────────────────────────────────────────
from media_helper import text_to_speech       # 글 → 소리 도우미

notice = ("새싹 카페를 찾아 주셔서 감사합니다. "   # ① 읽어 줄 안내문
          "오늘 오후 세 시부터 다섯 시까지 모든 음료를 천 원 할인해 드립니다. "
          "주문은 카운터에서 도와드리겠습니다.")

saved = text_to_speech(notice, "audio/notice_alloy.mp3")              # ② 기본 목소리
print("저장했어요:", saved)
saved = text_to_speech(notice, "audio/notice_nova.mp3", voice="nova")   # ③ 다른 목소리
print("저장했어요:", saved)
print("audio 폴더의 mp3 파일을 더블클릭해서 들어 보세요.")
