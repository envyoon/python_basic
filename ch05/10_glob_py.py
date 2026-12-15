# Q10. glob 모듈로 현재 디렉터리의 .py 파일만 찾아 출력합니다.
#
#   힌트:
#     - import glob
#     - glob.glob("패턴")  — * 는 "아무 문자열이나"
#     - 예: glob.glob("*.py")
#
#   Q9 (os.listdir) 와 차이: glob 은 패턴 매칭이 됨.


# 여기부터 작성
import glob

print(sorted(glob.glob("*.py")))