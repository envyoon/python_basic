# Q4. 다음 중 출력 결과가 다른 하나를 고릅니다.
#     (먼저 예상을 주석으로 적고, 그다음 실행해서 확인)

print("you" "need" "python")
print("you" + "need" + "python")
print("you", "need", "python")
print("".join(["you", "need", "python"]))

# 예상: 세번째.
# 이유: 값을 콤마로 여러 개 넘기면, 값 사이에 공백을 하나씩 넣어서 출력
