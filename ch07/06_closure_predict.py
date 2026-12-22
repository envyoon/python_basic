# 07-6. (헷갈리는 포인트) 출력을 먼저 예상하고 실행합니다.
#
#   예상 1 : 아래 그대로 실행하면 → ____
#   예상 2 : nonlocal 줄을 주석 처리하면 → ____
#   예상 3 : c1 과 c2 는 count 를 같이 쓸까요, 따로 쓸까요? → ____

def counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c1 = counter()
print(c1(), c1(), c1())

c2 = counter()
print(c2(), c1())

# 예상 1 : 1 2 3 \n 1 4
# 예상 2 : UnboundLocalError 에러
# 예상 3 : 따로씀 