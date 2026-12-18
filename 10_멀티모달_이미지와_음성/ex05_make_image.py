# ex05_make_image.py : 글로 설명하면 AI 가 그림을 그려 줘요 (이미지 생성)
# ── 전체 흐름 ──────────────────────────────────────────────
# ① 어떤 그림인지 프롬프트로 자세히 적어요 (무엇을 · 어떤 느낌으로 · 무엇은 빼고)
# ② make_image() 가 그림 모델에게 보내고, 받은 그림을 PNG 파일로 저장해요
# ③ 만든 그림을 ex02 처럼 다시 AI 에게 보여 주고, 설명대로 그렸는지 확인받아요
# ⚠️ 그림 한 장은 글 답보다 훨씬 비싸요. 반복문으로 여러 장 만들지 마세요.
# ────────────────────────────────────────────────────────
from common import get_llm                    # AI 를 만드는 함수
from media_helper import check_real_ai, make_image, photo_message   # 그림 · 사진 도우미

check_real_ai()                               # 연습 모드면 안내만 하고 끝나요

prompt = ("동네 카페의 겨울 메뉴 홍보 그림. 나무 탁자 위에 김이 나는 핫초코 한 잔과 "   # ① 무엇을
          "작은 딸기 케이크 한 조각. 따뜻하고 포근한 수채화 느낌. "                    # 어떤 느낌으로
          "그림 안에 글자는 넣지 마.")                                                 # 무엇은 빼고

print("그림을 만드는 중... (10 ~ 30초 걸려요)")
saved = make_image(prompt, "images/ex05_poster.png")   # ② 그림 만들기 + 저장
print("저장한 파일:", saved)

llm = get_llm(temperature=0)                  # ③ 만든 그림을 다시 보여 주고 확인받기
check = photo_message("이 그림에 무엇이 보이는지 두 문장으로 말해 줘. 그림 안에 글자가 있는지도 알려 줘.", [saved])
print("AI 가 본 그림:", llm.invoke([check]).content)
