# Q11. time 모듈로 현재 날짜와 시간을 아래 형식으로 출력합니다.
#
#   예: 2026/12/12 22:15:03
#
# 힌트:
#   - import time
#   - time.strftime("형식 문자열")  — "현재 시간"을 그 형식으로 문자열로 만들어 돌려줌
#   - %Y: 4자리 연도, %m: 월, %d: 일, %H: 시(24h), %M: 분, %S: 초


# 여기부터 작성
from datetime import date, datetime

now = datetime.now() 
s = now.strftime("%Y/%m/%d %H:%M:%S")
print(s)