# 06-4. 간단한 메모장. 터미널에서 이렇게 씁니다 (ch06 폴더 안에서 실행):
#
#     python3 04_memo.py -a "Life is too short"     → memo.txt 에 한 줄 추가
#     python3 04_memo.py -a "You need python"
#     python3 04_memo.py -v                         → 저장된 메모 전부 출력
#
#   설계
#     옵션과 메모 내용은 어디로 들어옵니까?  ________   (05장 Q8 / 04장 Q8)
#     -a 일 때 파일 모드 : ____     -v 일 때 파일 모드 : ____
#
#   조건: open 은 with 문과 encoding='utf-8' 로 씁니다.
#   더 해보기(선택): 인수 없이 실행하면 사용법을 출력 / memo.txt 가 없을 때 -v 하면?
#   (memo.txt 는 .gitignore 에 있어서 커밋되지 않습니다)


# 여기부터 작성
