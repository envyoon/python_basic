# 08-4. 도메인이 .com 또는 .net 인 이메일만 일치하는 정규식을 "전방 탐색" 으로 만듭니다.
#
#   기대 결과
#     park@naver.com True
#     kim@daum.net True
#     lee@myhome.co.kr False
#     choi@test.community False     ← 함정: com 으로 "시작"만 하는 것
#
#   전방 탐색: (?=...) 은 "뒤에 ... 가 오는지 보기만 하고, 결과에는 포함 안 함"


# 여기부터 작성
import re

mails = ["park@naver.com", "kim@daum.net", "lee@myhome.co.kr", "choi@test.community"]
