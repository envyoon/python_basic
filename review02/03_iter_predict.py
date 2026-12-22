# 둘째마당 묶음 복습 03 (07장 iterable / iterator). 출력을 먼저 예상합니다.
#
#   예상 1: ____
#   예상 2: ____
#   예상 3: ____
#   질문: nums 는 iterable 일까요 iterator 일까요? it 는요? (노트 07-3 이터레이터)

nums = [10, 20, 30]
it = iter(nums)

print(next(it))
print(list(it))
print(list(it), list(nums))
# 예상 1 : 10
# 예상 2 : [20, 30]
# 예상 3 : [] [10, 20, 30]