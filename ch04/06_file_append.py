# Q6. 사용자 입력을 받아 `test.txt` 에 계속 **추가**하는 프로그램을 만듭니다.
#     (여러 번 실행해도 앞의 내용이 지워지지 않아야 합니다)
#     실행할 때 한 번은 `java` 가 들어간 문장을 입력해 둡니다. Q7 에서 씁니다.

f = open('test.txt', 'a', encoding='utf-8')
while True:
    text = input('내용을 입력하세요(종료는 exit): ')
    if text == 'exit':
        break
    f.write(text + '\n')
f.close() 