# Q2. Calculator 를 상속받아 value 가 100 을 넘지 않는
#     MaxLimitCalculator 를 만듭니다. 더해서 100 이 넘으면 100 으로 고정합니다.
#
#   사용 예:
#     cal = MaxLimitCalculator()
#     cal.add(50)
#     cal.add(60)
#     print(cal.value)   # 100 (150 이 아님)
#     cal.add(20)
#     print(cal.value)   # 100 (여전히 100)
#
# 힌트: add 메서드를 오버라이딩합니다. 부모의 add 와 이름이 같으면 자식 것이 쓰입니다.

class Calculator:
    def __init__(self):
        self.value = 0

    def add(self, val):
        self.value += val


# 여기부터 작성
class MaxLimitCalculator(Calculator):
    def add(self, val):
        self.value += val
        if self.value >= 100:
            self.value = 100


cal = MaxLimitCalculator()
cal.add(50)
cal.add(60)
print(cal.value)
cal.add(20)
print(cal.value)