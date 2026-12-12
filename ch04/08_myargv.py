# Q8. 아래처럼 실행하면 숫자의 합(15)을 출력하는 스크립트를 만듭니다.
#
#     python3 08_myargv.py 1 2 3 4 5
#     → 15

def main():
    import sys
    args = sys.argv[1:]  # 명령행 인자 중 첫 번째(스크립트 이름 제외)부터 가져오기
    total = 0
    for arg in args:
        total += int(arg)  # 문자열을 정수로 변환하여 합산
    print(total)

if __name__ == "__main__":
    main()