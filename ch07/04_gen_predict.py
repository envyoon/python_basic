# 07-4. 실행하지 말고 출력을 먼저 예상해서 아래 주석에 적은 뒤, 실행해서 맞춰 봅니다.
#
#   예상:
#     ____
#     ____
#     ____
#     ____
#     ____
#     (C 는 나올까요?)

def gen():
    print("A")
    yield 1
    print("B")
    yield 2
    print("C")

g = gen()
print("시작")
print(next(g))
print(next(g))



# 더 해보기: 맨 아래에 print(next(g)) 를 한 줄 더 붙이면 무슨 일이 일어날까요? 예상하고 확인.
# 예상은 시작 A 1 B 2 아닌감 .. 