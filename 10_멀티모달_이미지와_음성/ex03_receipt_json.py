# ex03_receipt_json.py : 영수증 사진 → 정해진 모양(구조화 출력)으로 받아 코드로 검산하기
# ── 전체 흐름 ──────────────────────────────────────────────
# ① 영수증 모양 정하기: 가게 이름 · 날짜 · 품목 목록(이름 · 수량 · 금액) · 합계 (Part 04 의 구조화 출력)
# ② 사진 + 질문을 Receipt 모양으로만 답하는 AI 에게 보내요
# ③ AI 가 읽은 품목 금액을 for 문으로 더해서, AI 가 읽은 합계와 같은지 검산해요
#    → AI 는 "읽기" 를 맡고, 계산 · 확인은 코드가 맡아요
# ────────────────────────────────────────────────────────
from pydantic import BaseModel, Field         # 모양(설계도) 도구

from common import get_llm                    # AI 를 만드는 함수
from media_helper import check_real_ai, photo_message   # 사진 도우미

check_real_ai()                               # 구조화 출력은 연습 모드에서 안 돼요


class Item(BaseModel):                        # ① 품목 한 줄의 모양
    name: str = Field(description="품목 이름")
    quantity: int = Field(description="수량")
    price: int = Field(description="그 줄의 금액(원). 쉼표 없이 숫자만")


class Receipt(BaseModel):                     # 영수증 전체의 모양
    store: str = Field(description="가게 이름")
    date: str = Field(description="날짜. 예: 2026-12-18")
    items: list[Item] = Field(description="품목 목록")   # Item 여러 개
    total: int = Field(description="영수증에 적힌 합계 금액(원)")


reader = get_llm(temperature=0).with_structured_output(Receipt)   # ② Receipt 모양으로만 답하는 AI
message = photo_message("이 영수증 사진의 내용을 읽어 줘. 사진에 적힌 그대로 옮겨.", ["images/receipt.png"])
receipt = reader.invoke([message])            # 사진 → Receipt 객체

print("가게:", receipt.store, "| 날짜:", receipt.date)
item_sum = 0                                  # ③ 품목 금액을 더할 변수
for item in receipt.items:                    # 품목을 하나씩
    print("  -", item.name, "x", item.quantity, "=", item.price, "원")
    item_sum = item_sum + item.price          # 금액 더하기

print("영수증 합계:", receipt.total, "원")
print("품목을 더한 값:", item_sum, "원")
if item_sum == receipt.total:                 # 두 값이 같으면 제대로 읽은 거예요
    print("검산 결과: 맞아요 ✅")
else:
    print("검산 결과: 달라요 ❌ → 사람이 사진을 다시 확인해야 해요")
