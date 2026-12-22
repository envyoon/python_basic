# 둘째마당 묶음 복습 02 (07장 제너레이터 표현식). 출력을 먼저 예상합니다.
#
#   예상 1: ____
#   예상 2: ____

a = [x for x in range(4)]
print(sum(a), sum(a))

b = (x for x in range(4))
print(sum(b), sum(b))

#예상 1 : 6 6 
#예상 2 : 6 0  