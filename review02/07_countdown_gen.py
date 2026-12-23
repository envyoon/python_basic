# 둘째마당 묶음 복습 07 (07장 제너레이터). ch07 03번(even_gen)의 변형입니다.
#
#   n 부터 1 까지 하나씩 내려가며 내주는 제너레이터 countdown(n) 을 만들고,
#   for 문으로 꺼내 출력합니다. (next 를 직접 부르지 않고 for 로)
#
#   기대 결과
#     5
#     4
#     3
#     2
#     1
#
#   생각해 볼 것: 이번에는 끝이 있습니다. 1 까지 내준 뒤 for 는 왜 에러 없이 멈출까요?


# 여기부터 작성
def countdown(n):
    while n >= 1:
        yield n
        n -= 1

for x in countdown(5):
    print(x)