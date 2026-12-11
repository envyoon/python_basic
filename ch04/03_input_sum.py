# Q3. 아래 코드는 3 과 6 을 입력해도 9 가 아니라 36 이 나옵니다. 고칩니다.
#     (왜 36 이 나오는지 이유도 주석으로 적습니다)

input1 = input("첫 번째 숫자를 입력하세요: ")
input2 = input("두 번째 숫자를 입력하세요: ")
#total = input1 + input2
#print("두 수의 합은 %s입니다" % total)

total = int(input1) + int(input2)
print("두 수의 합은 %s입니다" % total)

# 이유: 문자열로 입력 받아 지니깐. total로 더할때 int(input1) 이런식으로 해야하는거 아닌가 ? 
# 그리고 %s는 내가 알기로 문자를 표시하는 그건데 .. 
