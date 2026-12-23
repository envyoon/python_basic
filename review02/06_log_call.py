# 둘째마당 묶음 복습 06 (07장 데코레이터). ch07 을 보지 말고 빈 상태에서 다시 짭니다.
#
#   함수가 호출될 때마다 "[호출] 함수이름" 을 출력하는 데코레이터 log_call
#
#   기대 결과
#     [호출] greet
#     안녕 kim
#     [호출] mul
#     12
#
#   막히면 순서만 떠올리기: 함수를 받는다 → 포장 함수를 만든다 → 포장 함수를 돌려준다


# 여기부터 작성
from functools import wraps

def log_call(func):
    @wraps(func)  
    def wrapper(*args, **kwargs):
        print(f"[호출] {func.__name__}")  
        result = func(*args, **kwargs)    
        return result                     
    return wrapper

# 확인 (위에서 만든 뒤 @log_call 을 붙이세요)
@log_call
def greet(name):
    return f"안녕 {name}"

@log_call
def mul(a, b):
    return a * b

print(greet("kim"))
print(mul(3, 4))
