# Q2. 입력받은 모든 수의 평균을 돌려주는 함수 `avg_numbers` 를 만듭니다.
#     (입력 개수는 정해져 있지 않습니다)
#
# 예: avg_numbers(1, 2)        → 1.5
#     avg_numbers(1, 2, 3, 4, 5) → 3.0

def avg_numbers(*args):
    if len(args) == 0: 
        return None
    result = 0
    for i in args:
        result = result + i
    avg = result / len(args)
    return avg

print(avg_numbers())
print(avg_numbers(1,2,3,4,5))
