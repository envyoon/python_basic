# 07-3. 0 부터 시작해 짝수를 "무한히" 만들어 내는 제너레이터 even_gen 을 만들고 앞의 5개만 출력합니다.
#
#   기대 결과: 0 2 4 6 8   (모양은 리스트든 한 줄씩이든 상관없음)
#
#   주의: 무한이라 list(even_gen()) 를 하면 끝나지 않습니다. (멈추려면 Ctrl + C)
#   JS 로 치면 function* evenGen() { ... yield ... } 와 같은 것입니다.


# 여기부터 작성

def even_gen():
    n = 0
    while True:
        # n 을 하나 내보내고 여기서 멈추기 (return 아님)
        yield n
        # n 을 다음 짝수로 바꾸기
        n += 2


g = even_gen()
for x in range(5):
    # g 에서 다음 값 하나 꺼내서 출력하기
    print(next(g))
