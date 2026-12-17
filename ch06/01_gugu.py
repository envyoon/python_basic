# 06-1. 구구단: 숫자 하나를 받아 그 단의 결과를 리스트로 "돌려주는" 함수 gugu 를 만듭니다.
#
#   설계 (먼저 채우고 시작)
#     함수 이름 : gugu
#     입력      : ________
#     출력      : ________   (print 가 아니라 return)
#     쓰는 모습 : result = gugu(2)
#
#   기대 결과: print(gugu(2))  →  [2, 4, 6, 8, 10, 12, 14, 16, 18]
#
#   (노트 예제는 while 입니다. 여기서는 for 와 range 로 짜 봅니다)


# 여기부터 작성
def gugu(value):
    ary = []
    for i in range(1,10):
        ary.append(value * i)
    return ary

print(list(gugu(2)))