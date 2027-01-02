"""09-4 Pydantic 모델 — 읽기용 예제

Pydantic = 자바 DTO + Bean Validation.
데이터 모양을 클래스로 선언하면 검증·변환을 자동으로 해준다.
"""

from pydantic import BaseModel, Field, ValidationError


# ─────────────────────────────────────────────
# 1. 모델 선언
# ─────────────────────────────────────────────
class Memo(BaseModel):
    title: str = Field(min_length=1, max_length=50)
    body: str = ""
    tags: list[str] = []


# ─────────────────────────────────────────────
# 2. 생성 — 생성자처럼 씀
# ─────────────────────────────────────────────
m = Memo(title="회의", tags=["a"])
print("▶ title:", m.title)                # 회의
print("▶ dump():", m.model_dump())        # dict 로
print("▶ json():", m.model_dump_json())   # JSON 문자열로


# ─────────────────────────────────────────────
# 3. 검증 실패
# ─────────────────────────────────────────────
try:
    Memo(title="")            # min_length=1 위반
except ValidationError as e:
    print("▶ error type:", e.errors()[0]["type"])   # string_too_short


# ─────────────────────────────────────────────
# 4. dict → 모델 (외부에서 받은 JSON 파싱용)
# ─────────────────────────────────────────────
m2 = Memo.model_validate({"title": "x", "body": "b"})
print("▶ from dict:", m2)


# ─────────────────────────────────────────────
# 5. 타입이 안 맞으면 ValidationError
#    Pydantic v2 는 문자열에 대해 엄격 — int 를 str 자리에 넣으면 거부
# ─────────────────────────────────────────────
try:
    Memo(title="태그에 숫자", tags=[1, 2, 3])
except ValidationError as e:
    print("▶ tags 타입 오류:", e.errors()[0]["type"])   # string_type


# ─────────────────────────────────────────────
# 6. 가변 초깃값 함정이 없다 — Pydantic 이 매번 새로 만들어줌
#    (02장의 def f(box=[]) 함정과 반대)
# ─────────────────────────────────────────────
a = Memo(title="A")
b = Memo(title="B")
a.tags.append("only_A")
print("▶ a.tags:", a.tags)   # ['only_A']
print("▶ b.tags:", b.tags)   # []  ← 공유 안 됨
