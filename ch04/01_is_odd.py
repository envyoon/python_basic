# Q1. 주어진 자연수가 홀수인지 짝수인지 판별하는 함수 `is_odd` 를 만듭니다.
#     (홀수면 True, 짝수면 False 를 돌려줍니다)
def is_odd(a):
    if a % 2 == 0:
        return False
    else:
        return True

def is_odd2(a):
    return a % 2 == 1

result = is_odd(3)
print(result)