# Q5. `A = [70, 60, 55, 75, 95, 90, 80, 80, 85, 100]` 의 평균을 `for` 문으로 구합니다.

A = [70, 60, 55, 75, 95, 90, 80, 80, 85, 100]


total = 0
for score in A:
    total += score
print(total / len(A));