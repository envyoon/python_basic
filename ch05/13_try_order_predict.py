# Q13. 아래 코드의 result 값을 예상합니다.
#     실행하기 전에 머리로 먼저 추적해 보세요.
#
# result = 0
# try:
#     [1, 2, 3][3]      # ← 어느 오류?
#     "a" + 1           # ← (여기까지 실행될까?)
#     4 / 0             # ← (여기는?)
# except TypeError:
#     result += 1
# except ZeroDivisionError:
#     result += 2
# except IndexError:
#     result += 3
# finally:
#     result += 4
# print(result)
#
# 힌트:
#   - try 블록은 "처음 오류가 난 줄에서 멈추고" 바로 except 로 간다.
#   - 뒤에 있는 줄들은 실행되지 않는다.
#   - finally 는 오류가 있든 없든 항상 실행된다.
#
# 예상: 7
# 이유: 인덱스 에러 날거같음 finally 

# 실행 결과:
result = 0
try:
    [1, 2, 3][3]
    "a" + 1
    4 / 0
except TypeError:
    result += 1
except ZeroDivisionError:
    result += 2
except IndexError:
    result += 3
finally:
    result += 4
print(result)
