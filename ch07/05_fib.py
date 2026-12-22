# 07-5. 피보나치 수를 n 개 만들어 내는 제너레이터 fib(n) 을 만들고, 타입 어노테이션을 붙입니다.
#
#   기대 결과: print(list(fib(10)))  →  [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
#
#   조건: 매개변수 n 과 리턴 타입 둘 다 어노테이션을 붙입니다 (리턴 타입은 노트 힌트 참고)
#   생각해 볼 것: fib(10) 을 부르는 순간 10개가 다 계산될까요?


# 여기부터 작성
from typing import Iterator

def fib(n: int) -> Iterator[int]:
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

print(list(fib(10)))