# 둘째마당 묶음 복습 04 (08장 match / search). 출력을 먼저 예상합니다.
#
#   예상 1: ____
#   예상 2: ____
#   예상 3: ____

import re

line = "2026-12-22 [ERROR] timeout"
print(re.match(r"\[ERROR\]", line))
print(re.search(r"\[ERROR\]", line) is not None)
print(re.findall(r"\d+", line))
