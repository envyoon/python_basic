# 복습 7. 단어를 몇 개든 받아서, 가나다(알파벳) 순으로 정렬한 리스트를 "돌려주는"
#        함수 sort_words 를 만듭니다.
#        그리고 함수 밖에서 그 결과를 1번부터 번호를 붙여 출력합니다.
#
#   사용 예:
#     result = sort_words("banana", "cherry", "apple")
#     (번호 붙여 출력)
#
#   기대 결과:
#     1. apple
#     2. banana
#     3. cherry
#
#   조건: 함수 안에서는 print 하지 않습니다. 번호는 enumerate 로 붙입니다.


# 여기부터 작성
def sort_words(*value):
    return sorted(value)

result = sort_words("banana", "cherry", "apple")

for i, w in enumerate(result, 1):
    print(f"{i}. {w}")