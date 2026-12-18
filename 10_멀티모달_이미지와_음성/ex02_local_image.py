# ex02_local_image.py : 내 컴퓨터의 사진 파일을 AI 에게 보여 주기
# ── 전체 흐름 ──────────────────────────────────────────────
# ① 사진 파일은 인터넷 주소가 없어요 → 파일 내용을 긴 글자(data URL)로 바꿔서 보내요
#    (바꾸는 일은 media_helper.py 의 image_to_data_url() 이 해 줘요)
# ② 바뀐 글자가 어떻게 생겼는지 앞부분만 출력해 봐요
# ③ photo_message() 로 질문 + 사진을 묶어 보내고 답을 출력해요
# ────────────────────────────────────────────────────────
from common import get_llm                    # AI 를 만드는 함수
from media_helper import check_real_ai, image_to_data_url, photo_message   # 사진 도우미

check_real_ai()                               # 연습 모드면 안내만 하고 끝나요

data_url = image_to_data_url("images/receipt.png")   # ① 사진 파일 → 긴 글자
print("바뀐 글자 앞부분:", data_url[:60], "...")      # ② 앞 60글자만 보기
print("전체 길이:", len(data_url), "글자")            # 사진이 클수록 길어져요 (요금도 늘어요)

llm = get_llm(temperature=0)                  # 사진을 볼 AI
message = photo_message("이 사진은 무엇이야? 가게 이름과 합계 금액도 알려 줘.", ["images/receipt.png"])   # ③ 질문 + 사진
answer = llm.invoke([message])                # 보내기
print("AI:", answer.content)
