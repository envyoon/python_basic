# 둘째마당 묶음 복습 01 (07장 yield). 실행하지 말고 출력을 먼저 예상해 아래에 적습니다.
#
#   예상:
#     ____
#     ____
#     ____
#   (에러가 난다면 어느 줄에서 무슨 에러인지도)

def countdown():
    print("준비")
    yield 3
    yield 2
    print("발사")

c = countdown()
print(next(c))
print(next(c))
print(next(c))
#준비 3 2 발사 하고 에러 ㅋ 