# Q1. 아래 Calculator 를 상속받아 minus(val) 메서드를 가진
#     UpgradeCalculator 를 만듭니다.
#
#   사용 예:
#     cal = UpgradeCalculator()
#     cal.add(10)
#     cal.minus(7)
#     print(cal.value)   # 3
#
# 힌트: 괄호 안에 부모 클래스 이름을 적습니다. 부모의 __init__·add 는 그대로 쓰고
#       minus 만 새로 추가하면 됩니다.

class Calculator:
    def __init__(self):
        self.value = 0

    def add(self, val):
        self.value += val


# 여기부터 작성
class UpgradeCalculator(Calculator):
    def minus(self, val):
        self.value -= val

cal = UpgradeCalculator()
cal.add(10)
cal.minus(7)
print(cal.value)