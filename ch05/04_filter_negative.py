# Q4. filter 와 lambda 를 써서 [1, -2, 3, -5, 8, -3] 에서
#     음수를 모두 제거한 리스트를 출력합니다.
#
#   기대 결과: [1, 3, 8]
#
# 힌트:
#   - filter(함수, 반복가능) → "함수가 True 를 돌려주는 요소만" 남김
#   - filter 결과는 리스트가 아니라 "한 번씩 꺼내는 객체". list() 로 감싸서 봄
#   - 조건은 lambda x: x > 0


# 여기부터 작성
ary = [1, -2, 3, -5, 8, -3]
test = filter(lambda x: x > 0, ary)
print(list(test))