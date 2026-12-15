# Q9. os 모듈을 써서 현재 디렉터리의 파일·폴더 목록을 출력합니다.
#
#   (이 스크립트가 있는 위치 ch05/ 에서 실행하면 ch05 안의 파일들이 보여야 함)
#
# 힌트:
#   - import os
#   - os.listdir('.')  ← '.' 는 "현재 디렉터리"


# 여기부터 작성
import os
value = os.listdir('.')

print(value)