# 08-7. 응용 (업무 연결): 로그 파일에서 ERROR 줄만 골라 "시각  메시지" 로 뽑아 냅니다.
#
#   시험 파일: 같은 폴더의 sample_log.txt
#     python3 07_app_log_error.py sample_log.txt
#
#   기대 결과
#     ERROR 3건
#     09:14:07  DB connection timeout
#     10:02:55  NullPointerException at UserService
#     13:40:01  File not found: config.xml
#
#   함정: 메시지 안에 "error" 라는 단어만 들어간 INFO 줄은 빼야 합니다 (대소문자, 위치)
#   쓸 것: sys.argv, with open, 그룹 (시각과 메시지를 따로 잡기)
#   더 해보기(선택): 결과를 error_only.txt 로 저장 (06장 파일 쓰기)


# 여기부터 작성
import re
import sys

# 1. 명령줄 인자 확인 (python3 07_app_log_error.py sample_log.txt)
if len(sys.argv) < 2:
    print("사용법: python3 07_app_log_error.py <로그파일>")
    sys.exit(1)

log_path = sys.argv[1]

# 2. 정규식 패턴 정의
# 실제 로그 형식: 2026-12-22 09:14:07 [ERROR] DB connection timeout
# - ^\d{4}-\d{2}-\d{2}\s+ : 줄 맨 앞의 날짜와 공백 (그룹으로 안 묶음)
# - (\d{2}:\d{2}:\d{2})   : 그룹 1 (시각)
# - \[ERROR\]             : 대괄호가 포함된 ERROR (INFO 줄 안의 소문자 error 제외)
# - (.+)$                 : 그룹 2 (메시지)
pattern = re.compile(r"^\d{4}-\d{2}-\d{2}\s+(\d{2}:\d{2}:\d{2})\s+\[ERROR\]\s+(.+)$")

results = []

# 3. 파일 읽기 및 매칭
with open(log_path, "r", encoding="utf-8") as f:
    for line in f:
        match = pattern.match(line.strip())
        if match:
            time_str, msg = match.groups()
            results.append(f"{time_str}  {msg}")

# 4. 결과 출력
print(f"ERROR {len(results)}건")
for r in results:
    print(r)

# 5. (선택) error_only.txt 로 저장
with open("error_only.txt", "w", encoding="utf-8") as f:
    f.write(f"ERROR {len(results)}건\n")
    for r in results:
        f.write(r + "\n")