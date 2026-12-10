# Q2. `while` 문으로 1부터 1000까지의 자연수 중 3의 배수의 합을 구합니다.

i = 0
total = 0 
while True:
    i += 1
    if i % 3 == 0: total += i
    if i == 1000:
        break

print(total)