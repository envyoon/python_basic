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
