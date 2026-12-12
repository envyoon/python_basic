# Q7. `test.txt` 안의 `java` 라는 단어를 모두 `python` 으로 바꿔 저장합니다.
#     (Q6 을 먼저 실행해서 test.txt 에 java 가 들어간 줄이 있어야 합니다)

# Q6. 사용자 입력을 받아 `test.txt` 에 계속 **추가**하는 프로그램을 만듭니다.
#     (여러 번 실행해도 앞의 내용이 지워지지 않아야 합니다)
#     실행할 때 한 번은 `java` 가 들어간 문장을 입력해 둡니다. Q7 에서 씁니다.

def main():
    # 파일 읽기
    with open('test.txt', 'r', encoding='utf-8') as f:
        content = f.read()

    # 'java'를 'python'으로 바꾸기
    updated_content = content.replace('java', 'python')

    # 파일 쓰기 (덮어쓰기)
    with open('test.txt', 'w', encoding='utf-8') as f:
        f.write(updated_content)

if __name__ == "__main__":
    main() 
