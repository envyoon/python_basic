# 07-2. 함수가 호출될 때마다 "[호출] 함수이름" 을 출력하는 데코레이터 log_call 을 만듭니다.
#
#   기대 결과
#     [호출] hello
#     hello python
#     [호출] add
#     3
#
#   조건
#     - 인수 개수가 다른 함수(hello 는 1개, add 는 2개) 둘 다에 붙일 수 있어야 합니다
#     - 원래 함수의 return 값이 그대로 나와야 합니다 (print 만 하고 끝내면 None)
#   생각해 볼 것: @log_call 은 hello = log_call(hello) 와 같습니다. 그럼 log_call 은 무엇을 돌려줘야 할까요?


# 여기부터 작성



# 확인 (데코레이터를 만든 뒤 아래 두 함수 위에 @log_call 을 붙이세요)
def hello(name):
    return f"hello {name}"

def add(a, b):
    return a + b

print(hello("python"))
print(add(1, 2))
