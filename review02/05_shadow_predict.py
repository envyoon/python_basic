# 둘째마당 묶음 복습 05 (07장 07번 함정: 같은 이름 덮어쓰기). 출력을 먼저 예상합니다.
#
#   예상: ____   (에러라면 어느 줄에서 왜?)

scores = [80, 90, 100]
sum = 0
for s in scores:
    sum += s
print(sum)
print(sum([1, 2, 3]))
