# 06-5. 파일의 탭 문자를 공백 4개로 바꿔 다른 파일에 저장합니다.
#
#     python3 05_tabto4.py tab_sample.txt test.txt
#
#   - tab_sample.txt 는 줄 앞에 탭이 들어 있는 시험용 파일입니다 (같은 폴더에 있음)
#   - 결과 파일은 test.txt 로 하세요 (.gitignore 에 있어서 커밋 안 됨)
#   - 확인: VS Code 에서 test.txt 를 열고 들여쓰기를 드래그해 보면 탭이 아니라 공백 4칸
#
#   설계: 읽기 → 바꾸기 → 쓰기. 한 단계씩 print 로 확인하면서 만듭니다.
#   힌트가 필요하면: 탭 문자는 "\t", 공백 4개는 " " * 4


# 여기부터 작성
import sys

src = sys.argv[1]  # 원본 파일 (tab_sample.txt)
dst = sys.argv[2]  # 저장할 파일 (test.txt)

# 1. 읽기
with open(src, "r", encoding="utf-8") as f:
    tab_content = f.read()

print("--- 바꾸기 전 (repr) ---")
print(repr(tab_content))

# 2. 바꾸기 (탭 "\t" -> 공백 4개 " " * 4)
space_content = tab_content.replace("\t", " " * 4)

print("--- 바꾼 후 (repr) ---")
print(repr(space_content))

# 3. 쓰기
with open(dst, "w", encoding="utf-8") as f:
    f.write(space_content)

print(f"{dst} 저장 완료!")