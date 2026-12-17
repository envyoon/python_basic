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

import sys

# [선택] 인수 없이 실행하면 사용법 출력
if len(sys.argv) < 2:
    print("사용법:")
    print('  메모 추가: python3 04_memo.py -a "메모 내용"')
    print("  메모 보기: python3 04_memo.py -v")
    sys.exit()

option = sys.argv[1]

if option == "-a":
    # 메모 내용이 입력되지 않았을 때를 대비한 방어 코드
    if len(sys.argv) < 3:
        print('추가할 메모 내용을 입력하세요. 예: python3 04_memo.py -a "Life is too short"')
        sys.exit()
        
    memo = sys.argv[2]
    with open("memo.txt", "a", encoding="utf-8") as f:
        f.write(memo + "\n")

elif option == "-v":
    # [선택] memo.txt 가 없을 때 예외 처리
    try:
        with open("memo.txt", "r", encoding="utf-8") as f:
            memo = f.read()
            print(memo, end="")  # 파일 끝의 줄바꿈이 중복 출력되지 않도록 end="" 사용
    except FileNotFoundError:
        print("저장된 메모가 없습니다. 먼저 -a 옵션으로 메모를 추가해 주세요.")

else:
    print(f"알 수 없는 옵션입니다: {option}")
    print("사용 가능한 옵션: -a (추가), -v (보기)")