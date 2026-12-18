# media_helper.py : Part 10 예제가 함께 쓰는 도우미 (사진 · 그림 · 소리)
# 예제에서는 함수 이름과 쓰는 법만 알면 돼요. 안쪽은 궁금할 때 천천히 읽어 보세요.
# ── 전체 흐름 ──────────────────────────────────────────────
# ① photo_message(): 질문 글자 + 사진들 → AI 에게 보낼 HumanMessage 하나로 묶기
# ② image_to_data_url(): 내 컴퓨터의 사진 파일 → 인터넷 주소처럼 쓸 수 있는 긴 글자(data URL)
# ③ make_image() · text_to_speech() · speech_to_text(): 그림 만들기 · 글→소리 · 소리→글
#    (이 셋은 OpenAI 의 전용 창구를 써서, .env 의 서버 주소가 OpenAI 일 때만 동작해요)
# ④ check_real_ai(): 연습 모드면 안내를 출력하고 예제를 끝내요
# ────────────────────────────────────────────────────────
import base64                                 # 파일(바이트)을 글자로 바꾸는 도구
import sys                                    # 프로그램을 끝내는 sys.exit() 를 쓰려고

from langchain_core.messages import HumanMessage   # 사람이 보내는 메시지

from common import API_KEY, BASE_URL, PRACTICE_MODE   # .env 에서 읽은 주소 · 키 · 연습 모드 여부

# 그림 · 소리에 쓰는 OpenAI 모델 이름 (값이 바뀌면 여기만 고치면 돼요)
IMAGE_MODEL = "gpt-image-2"                   # 그림을 만드는 모델 (2026-12 기준 OpenAI 그림 모델)
SPEECH_MODEL = "gpt-4o-mini-tts"              # 글자를 소리로 읽어 주는 모델 (TTS)
LISTEN_MODEL = "gpt-4o-mini-transcribe"       # 소리를 듣고 글자로 받아 적는 모델 (STT)


def check_real_ai():
    """연습 모드(키 없음)면 안내를 출력하고 예제를 끝내요."""
    if PRACTICE_MODE:                         # 키가 없으면
        print("[연습 모드] 이 예제는 진짜 AI 가 사진 · 소리를 봐야 해서 키가 필요해요.")
        print(".env 에 API 키를 넣고 다시 실행하세요.")
        sys.exit()                            # 여기서 프로그램을 끝내요


def image_to_data_url(path):
    """사진 파일을 'data:image/png;base64,....' 모양의 긴 글자로 바꿔요."""
    file = open(path, "rb")                   # "rb" = 글자가 아닌 바이트(read binary)로 열기
    data = file.read()                        # 파일 내용 전부 읽기 (바이트)
    file.close()                              # 다 읽었으면 닫기
    text = base64.b64encode(data).decode("ascii")   # 바이트 → 영어 · 숫자로만 된 긴 글자
    if path.lower().endswith(".png"):         # 파일 끝 이름으로 사진 종류 정하기
        kind = "image/png"
    else:
        kind = "image/jpeg"                   # .jpg · .jpeg 는 이 종류
    return "data:" + kind + ";base64," + text   # "이건 사진이고, 내용은 이 글자예요" 라는 표시


def photo_message(question, photos):
    """질문 글자 하나 + 사진 목록 → HumanMessage 하나로 묶어요.
    photos 칸에는 인터넷 주소(https://...)나 내 컴퓨터 파일 경로를 넣어요."""
    parts = [{"type": "text", "text": question}]   # 첫 조각: 질문 글자
    for photo in photos:                      # 사진을 하나씩 조각으로 더해요
        if photo.startswith("http"):          # 인터넷 주소면 그대로
            url = photo
        else:                                 # 내 컴퓨터 파일이면 data URL 로 바꿔서
            url = image_to_data_url(photo)
        parts.append({"type": "image_url", "image_url": {"url": url}})   # 사진 조각
    return HumanMessage(content=parts)        # 글자 + 사진 조각 목록을 한 메시지로


def _openai_client():
    """그림 · 소리용 OpenAI 클라이언트를 만들어요. 서버가 OpenAI 가 아니면 안내하고 끝내요."""
    check_real_ai()                           # 연습 모드면 여기서 끝
    if "api.openai.com" not in BASE_URL:      # OpenRouter 같은 다른 서버면
        print("이 예제(그림 만들기 · 소리)는 OpenAI 키로 만들고 확인했어요.")
        print(".env 의 LLM_BASE_URL 이 https://api.openai.com/v1 일 때 실행돼요. (지금:", BASE_URL, ")")
        sys.exit()                            # 여기서 프로그램을 끝내요
    from openai import OpenAI                 # LangChain 이 안에서 쓰는 바로 그 라이브러리 (Part 02 원리 엿보기)
    return OpenAI(base_url=BASE_URL, api_key=API_KEY)


def make_image(prompt, save_path):
    """글로 설명하면 AI 가 그림을 그려 save_path 에 PNG 로 저장해요."""
    client = _openai_client()                 # OpenAI 창구 준비 (다른 서버면 안내하고 끝)
    result = client.images.generate(          # 그림 만들기 창구
        model=IMAGE_MODEL,                    # 그림 모델
        prompt=prompt,                        # 어떤 그림인지 글로 설명
        size="1024x1024",                     # 크기 (가로 x 세로 픽셀)
        quality="low",                        # 품질: low 가 가장 싸고 빨라요 (medium · high 도 있어요)
    )
    text = result.data[0].b64_json            # 그림은 base64 글자로 와요
    data = base64.b64decode(text)             # 글자 → 바이트 (image_to_data_url 의 반대)
    file = open(save_path, "wb")              # "wb" = 바이트로 쓰기(write binary)
    file.write(data)                          # 파일에 저장
    file.close()                              # 다 썼으면 닫기
    return save_path                          # 저장한 파일 경로를 돌려줘요


def text_to_speech(text, save_path, voice="alloy"):
    """글자를 소리(mp3)로 만들어 save_path 에 저장해요. (TTS: Text To Speech)"""
    client = _openai_client()                 # OpenAI 창구 준비
    result = client.audio.speech.create(      # 글 → 소리 창구
        model=SPEECH_MODEL,                   # 읽어 주는 모델
        voice=voice,                          # 목소리 종류 (alloy · nova · onyx 등)
        input=text,                           # 읽을 글자
    )
    file = open(save_path, "wb")              # 소리도 바이트라서 "wb"
    file.write(result.content)                # 받은 mp3 내용을 그대로 저장
    file.close()                              # 다 썼으면 닫기
    return save_path                          # 저장한 파일 경로를 돌려줘요


def speech_to_text(audio_path):
    """소리 파일(mp3 · wav · m4a)을 듣고 받아 적은 글자를 돌려줘요. (STT: Speech To Text)"""
    client = _openai_client()                 # OpenAI 창구 준비
    file = open(audio_path, "rb")             # 소리 파일을 바이트로 열기
    result = client.audio.transcriptions.create(   # 소리 → 글 창구
        model=LISTEN_MODEL,                   # 받아 적는 모델
        file=file,                            # 들을 파일
    )
    file.close()                              # 다 들었으면 닫기
    return result.text                        # 받아 적은 글자
