# 둘째마당 묶음 복습 08 (07장 데코레이터 + 05장 time). 실행 시간을 재는 데코레이터 timer.
#
#   기대 결과 (숫자는 조금씩 다름)
#     [slow_mul] 0.30초
#     12
#
#   주의: 07장 때 걸린 함정 (import time 다음 from time import time) 을 다시 밟지 않기
#   더 해보기(선택): @timer 와 @log_call 을 두 줄로 쌓아 보고, 어느 쪽이 먼저 찍히는지 예상 → 확인


# 여기부터 작성
import time



# 확인
def slow_mul(a, b):
    time.sleep(0.3)
    return a * b

print(slow_mul(3, 4))
