# 정답_문제1.py : 영수증 사진에서 가장 비싼 품목 찾기 + 두 사람이 나눠 낼 금액 계산하기
# ── 전체 흐름 ──────────────────────────────────────────────
# ① ex03 과 같은 Receipt 모양으로 영수증을 읽어요 (AI 는 "읽기" 만)
# ② for 문으로 한 개 값(금액 ÷ 수량)이 가장 큰 품목을 찾아요 (계산은 코드가)
# ③ 합계를 두 사람이 나눠 내면 한 사람에 얼마인지 계산해요 (100원 단위 올림)
# ────────────────────────────────────────────────────────
from pydantic import BaseModel, Field         # 모양(설계도) 도구

from common import get_llm                    # AI 를 만드는 함수
from media_helper import check_real_ai, photo_message   # 사진 도우미

check_real_ai()                               # 구조화 출력은 연습 모드에서 안 돼요


class Item(BaseModel):                        # 품목 한 줄의 모양
    name: str = Field(description="품목 이름")
    quantity: int = Field(description="수량")
    price: int = Field(description="그 줄의 금액(원). 쉼표 없이 숫자만")


class Receipt(BaseModel):                     # 영수증 전체의 모양
    store: str = Field(description="가게 이름")
    items: list[Item] = Field(description="품목 목록")
    total: int = Field(description="영수증에 적힌 합계 금액(원)")


reader = get_llm(temperature=0).with_structured_output(Receipt)   # ① 읽기
message = photo_message("이 영수증 사진의 내용을 읽어 줘. 사진에 적힌 그대로 옮겨.", ["images/receipt.png"])
receipt = reader.invoke([message])            # 사진 → Receipt 객체

best_name = ""                                # ② 지금까지 가장 비싼 품목 이름
best_price = 0                                # 그 품목의 한 개 값
for item in receipt.items:
    one_price = item.price // item.quantity   # 한 개 값 = 금액 ÷ 수량 (// 는 몫만)
    print(item.name, "한 개:", one_price, "원")
    if one_price > best_price:                # 더 비싼 것을 찾으면 바꿔 둬요
        best_price = one_price
        best_name = item.name                 # 그 품목 이름도 함께 기억
print("가장 비싼 품목:", best_name, "(", best_price, "원 )")

people = 2                                    # ③ 나눠 낼 사람 수
share = receipt.total / people                # 한 사람 몫 (소수가 나올 수 있어요)
share_100 = int(share / 100)                  # 100원 단위로 몇 개인지 (버림)
if share_100 * 100 < share:                   # 버린 부분이 있으면
    share_100 = share_100 + 1                 # 100원 하나 더 (올림)
print("합계", receipt.total, "원을", people, "명이 나누면 한 사람에", share_100 * 100, "원")
