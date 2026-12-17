# 06-6. 지정한 폴더부터 시작해 그 아래 모든 하위 폴더의 .py 파일 경로를 출력합니다.
#
#   시험: 저장소 맨 위에서 실행하면 ch01 ~ ch06, review01 의 .py 가 전부 나와야 합니다.
#     cd ~/dev/my-app/python_basic
#     python3 ch06/06_search_py.py
#
#   쓸 것 (05장 Q9 os 모듈)
#     os.listdir(경로)            폴더 안 목록
#     os.path.join(경로, 이름)     전체 경로 만들기
#     os.path.isdir(경로)         폴더인지
#     os.path.splitext(경로)      ('이름', '.확장자') 로 나눔
#
#   핵심: 폴더를 만나면 "자기 자신(함수)을 다시 부릅니다" (재귀)
#   주의: .venv 폴더까지 들어가면 엄청 많이 나옵니다. 나오면 그 폴더는 건너뛰게 해 보세요(선택).


# 여기부터 작성
import os

def search_py(dirname):
    try:
        filenames = os.listdir(dirname)
    except PermissionError:
        return

    for filename in filenames:
        full_filename = os.path.join(dirname, filename)

        if os.path.isdir(full_filename):
            # .venv 등 가상환경이나 숨김 폴더 건너뛰기
            if filename == ".venv":
                continue
            # 폴더를 만나면 자기 자신을 다시 호출 (재귀)
            search_py(full_filename)
        else:
            # 확장자만 분리해서 .py 인지 확인
            ext = os.path.splitext(full_filename)[1]
            if ext == ".py":
                print(full_filename)


if __name__ == "__main__":
    # 현재 실행한 폴더(".")부터 탐색 시작
    search_py(".")