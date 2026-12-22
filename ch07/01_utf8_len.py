# 07-1. "파이썬" 을 UTF-8 로 인코딩한 바이트의 길이를 "먼저 예상"하고 확인합니다.
#
#   예상 (실행 전에 적기)
#     len("파이썬")                    → ____
#     len("파이썬".encode("utf-8"))    → ____
#     len("abc".encode("utf-8"))      → ____
#
#   더 해보기: 바이트를 다시 문자열로 되돌려 보세요. (encode 의 반대 방향은?)
#   함정 확인(선택): "파이썬".encode("euc-kr") 를 utf-8 로 decode 하면?


# 여기부터 작성
print(len("파이썬")) # 3
print(len("파이썬".encode("utf-8"))) # 9
print(len("abc".encode("utf-8"))) # 3