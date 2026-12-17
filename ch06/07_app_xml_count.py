# 06-7. 응용 과제 (업무 연결): 폴더 안 .xml 파일 개수와 총 줄 수를 셉니다.
#
#   시험 폴더: 이 파일 옆 xml_sample/ (xml 3개, 일부러 하위 폴더 하나 포함)
#     python3 07_app_xml_count.py xml_sample
#
#   기대 결과:
#     xml 파일: 3개
#     총 줄 수: 12줄
#
#   쓸 것: sys.argv(폴더 받기), os.walk 또는 06-6 에서 만든 방식, with open, 줄 세기
#   더 해보기(선택): 파일마다 "경로  줄수" 를 줄 수 많은 순으로 출력 (sorted 의 key=)


# 여기부터 작성
import os
import sys


def count_xml(dirname):
    results = []  # (파일경로, 줄수) 저장할 리스트
    total_lines = 0

    # os.walk로 하위 폴더까지 한 번에 순회
    for root, dirs, files in os.walk(dirname):
        for filename in files:
            # 확장자가 .xml인지 확인 (대소문자 무관하게 .lower() 처리)
            if os.path.splitext(filename)[1].lower() == ".xml":
                full_path = os.path.join(root, filename)

                with open(full_path, "r", encoding="utf-8") as f:
                    line_count = len(f.readlines())

                results.append((full_path, line_count))
                total_lines += line_count

    # 기대 결과 출력
    print(f"xml 파일: {len(results)}개")
    print(f"총 줄 수: {total_lines}줄")

    # (선택) 줄 수가 많은 순으로 출력
    print("\n[파일별 줄 수 (많은 순)]")
    for path, lines in sorted(results, key=lambda x: x[1], reverse=True):
        print(f"{path}  {lines}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("사용법: python3 07_app_xml_count.py <폴더경로>")
        sys.exit(1)

    target_dir = sys.argv[1]
    count_xml(target_dir)