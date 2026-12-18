# ex04_part_check.py : 정상 부품 사진과 비교해서 불량을 찾아내기 (사진 두 장 보내기)
# ── 전체 흐름 ──────────────────────────────────────────────
# ① 검사 결과 모양 정하기: 판정(정상 / 불량 중 하나) · 찾은 문제 목록 · 이유
# ② 검사할 사진을 하나씩: [기준 사진(정상), 검사할 사진] 두 장을 한 메시지에 담아 보내요
# ③ 판정과 문제 목록을 출력해요
#    YOLO 는 "무엇이 어디에" 를 빨리 찾고, LLM 은 "무엇이 왜 이상한지" 를 말로 설명해요
# ────────────────────────────────────────────────────────
from typing import Literal                    # "이 중 하나만" 을 정하는 도구

from pydantic import BaseModel, Field         # 모양(설계도) 도구

from common import get_llm                    # AI 를 만드는 함수
from media_helper import check_real_ai, photo_message   # 사진 도우미

check_real_ai()                               # 구조화 출력은 연습 모드에서 안 돼요


class Inspection(BaseModel):                  # ① 검사 결과의 모양
    result: Literal["정상", "불량"] = Field(description="판정")   # 둘 중 하나만
    problems: list[str] = Field(description="찾은 문제 목록. 정상이면 빈 목록")
    reason: str = Field(description="판정 이유 한 문장")


inspector = get_llm(temperature=0).with_structured_output(Inspection)   # Inspection 으로만 답하는 AI
question = ("너는 금속 와셔(가운데 구멍이 있는 둥근 판) 검사원이야. "
            "첫 번째 사진은 정상 제품의 기준 사진이고, 두 번째 사진이 검사할 제품이야. "
            "기준 사진과 비교해서 금 · 깨짐 · 이 빠짐 · 녹 · 얼룩이 있으면 불량이야.")

for photo in ["images/part_ok.png", "images/part_bad.png"]:   # ② 검사할 사진을 하나씩
    message = photo_message(question, ["images/part_ok.png", photo])   # [기준, 검사할 사진]
    report = inspector.invoke([message])
    print("검사한 사진:", photo)               # ③ 결과 출력
    print("  판정:", report.result)
    for problem in report.problems:           # 문제 목록 (정상이면 한 줄도 없어요)
        print("  문제:", problem)
    print("  이유:", report.reason)
