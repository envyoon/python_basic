# Q5. 아래 코드는 "Life is too short" 대신 빈 문자열이 나옵니다. 왜인지 찾아 고칩니다.
#     (ch04 폴더 안에서 실행합니다: cd ch04 → python3 05_file_close.py)

f1 = open("test.txt", 'w')
f1.write("Life is too short")

f1.close()

f2 = open("test.txt", 'r')
print(f2.read())

# 이유: 이 요청이 끝나야지 작성이 써져서 바로 read하면 안읽어짐 ! 버퍼에 들어가있음 
