# 정답_문제1.py : 분류 그래프에 '칭찬' 갈림길 더하기
# ── 전체 흐름 ──────────────────────────────────────────────
# ex06 과 같은 모양에 길을 하나 더해요:
# START → classify → route ─┬ 환불 → refund ─┐
#                           ├ 배송 → delivery ┤
#                           ├ 칭찬 → praise ──┼→ END   (① ~ ④ 가 새로 더한 곳)
#                           └ 기타 → other ───┘
# 그림 images/정답_문제1_graph.png 에서 갈림길이 4개인지 확인해 보세요
# ────────────────────────────────────────────────────────
from typing import Literal, TypedDict         # "이 중 하나" · 메모장 칸

from langgraph.graph import END, START, StateGraph   # 그래프 도구
from pydantic import BaseModel                # 분류 결과 모양

from common import get_llm                    # AI 를 만드는 함수
from graph_image import save_graph            # 그래프 그림 저장 도우미

llm = get_llm(temperature=0)                  # 분류는 정답이 있는 일이라 온도 0


class Category(BaseModel):                    # 분류 결과 모양
    category: Literal["환불", "배송", "칭찬", "기타"]      # ① 분류에 칭찬 추가


classifier = llm.with_structured_output(Category)   # 넷 중 하나로만 답하는 분류 AI (Part 04)


class State(TypedDict):                       # 메모장(상태)의 칸 세 개
    question: str                             # 고객 문의 (처음에 넣어요)
    category: str                             # classify 노드가 채워요
    answer: str                               # 담당 노드가 채워요


def classify(state: State):                   # 노드: 분류
    result = classifier.invoke("고객 문의를 분류해: " + state["question"])
    return {"category": result.category}      # 바꿀 칸(category)만 돌려줘요


def refund(state: State):                     # 환불 담당: AI 없이 정해진 안내
    return {"answer": "환불 담당: 주문 번호를 알려 주시면 3일 안에 처리해 드려요."}


def delivery(state: State):                   # 배송 담당: AI 없이 정해진 안내
    return {"answer": "배송 담당: 운송장 번호로 배송 위치를 확인해 드릴게요."}


def praise(state: State):                    # ② 칭찬 노드: AI 가 감사 인사를 써요
    answer = llm.invoke("고객의 칭찬에 고객센터로서 감사 인사를 한 문장으로 써: " + state["question"])
    return {"answer": "감사 담당: " + answer.content}   # 메모장의 answer 칸에


def other(state: State):                      # 기타: AI 상담원이 답해요
    answer = llm.invoke("고객센터 상담원으로서 친절하게 한 문장으로 답해: " + state["question"])
    return {"answer": "상담원: " + answer.content}   # 메모장의 answer 칸에


def route(state: State):                      # 갈림길 표지판
    if state["category"] == "환불":
        return "refund"                       # 환불 노드로
    if state["category"] == "배송":           # 배송이면
        return "delivery"                     # 배송 노드로
    if state["category"] == "칭찬":            # ③ 갈림길에 칭찬 추가
        return "praise"
    return "other"                            # 나머지는 모두


graph = StateGraph(State)                     # 그래프 설계도
graph.add_node("classify", classify)
graph.add_node("refund", refund)              # (노드 이름, 함수)
graph.add_node("delivery", delivery)          # (노드 이름, 함수)
graph.add_node("praise", praise)              # ③ 칭찬 노드
graph.add_node("other", other)                # (노드 이름, 함수)
graph.add_edge(START, "classify")             # 시작 → 분류
graph.add_conditional_edges("classify", route,
                            ["refund", "delivery", "praise", "other"])   # 갈 수 있는 노드에 praise 도 추가
graph.add_edge("refund", END)
graph.add_edge("delivery", END)               # 끝으로
graph.add_edge("praise", END)                 # ④ 칭찬 노드도 끝으로
graph.add_edge("other", END)
app = graph.compile()                         # 완성
save_graph(app, "정답_문제1_graph.png")        # 갈림길 4개짜리 그림

questions = [                                      # 칭찬 · 환불 · 칭찬(돌려 말한 칭찬)
    "직원분이 정말 친절했어요. 감사합니다!",
    "환불 신청은 어떻게 해요?",
    "포장이 예뻐서 선물하기 좋았어요",
]
for question in questions:                    # 질문을 하나씩
    result = app.invoke({"question": question})   # 처음 메모장에는 question 만
    print("[" + result["category"] + "]", question)   # [분류] 문의
    print("   →", result["answer"])
