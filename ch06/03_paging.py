# 06-3. 게시물 총 개수 m 과 한 페이지 게시물 수 n 을 받아
#       총 페이지 수를 돌려주는 함수 get_total_page(m, n) 를 만듭니다.
#
#   | m  | n  | 결과 |
#   | 5  | 10 | 1    |
#   | 15 | 10 | 2    |
#   | 25 | 10 | 3    |
#   | 30 | 10 | 3    |   ← 경계값. 여기서 틀리기 쉽습니다
#
#   아래 확인 코드가 모두 True 가 나오면 통과입니다.


# 여기부터 작성
# 페이지 총 개수 m
# 한 페이지 개시물 수 n
def get_total_page(m,n):
    # m 이 n 보다 작으면 결과는 1
    # m 이 n 보다 크면 m / n 해서 나온 실수 +1
    # 근데 m % n 이 0 이면 +1을 하지않음.
    # m, n 이 10 이면 1 고정 
    v = int(0)
    if m < n:
        return 1
    elif m == n:
        return 1
    elif m > n:
        if m % n != 0:
            v += 1
        v += m // n
    return v
        


# 확인 (지우지 마세요)
print(get_total_page(5, 10) == 1)
print(get_total_page(15, 10) == 2)
print(get_total_page(25, 10) == 3)
print(get_total_page(30, 10) == 3)
print(get_total_page(10, 10) == 1)
print(get_total_page(20, 20) == 1)
