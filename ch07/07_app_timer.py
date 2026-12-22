# 07-7. 응용 (셋째마당 미리보기): 함수가 걸린 시간을 재서 출력하는 데코레이터 timer 를 만듭니다.
#
#   기대 결과 (숫자는 조금씩 다름)
#     [slow_add] 0.50초
#     3
#
#   쓸 것: 05장의 time 모듈 (time.time() 으로 시작·끝 시각 차이), 07-2 의 데코레이터 모양
#   조건: 걸린 시간은 소수점 둘째 자리까지 (f-string 의 :.2f)
#   더 해보기(선택): 07-2 의 log_call 과 같이 붙여 보세요. @ 두 줄을 쌓으면 어떤 순서로 찍힐까요?
#   LLM API 호출이 몇 초 걸렸는지 재는 데 실제로 이런 데코레이터를 씁니다.

import time

# 여기부터 작성
from functools import wraps
import time

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        #전처리
        start = time.time()
        result = func(*args, **kwargs)
        #후처리
        end = time.time()
        print(f"[{func.__name__}] {end - start:.2f}초")
        return result
    return wrapper



# 확인 (timer 를 만든 뒤 @timer 를 붙이세요)
@timer
def slow_add(a, b):
    time.sleep(0.5)
    return a + b

print(slow_add(1, 2))
