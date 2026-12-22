# 08-2. 실행하지 말고 출력을 먼저 예상합니다. 그다음 실행해서 맞춰 봅니다.
#
#   예상: m.group() → ____ / m.start() → ____ / m.end() → ____ / 합 → ____
#   생각해 볼 것: 문자열 맨 앞이 "5" 인데 match 였다면 결과가 어떻게 될까요?

import re
p = re.compile("[a-z]+")
m = p.search("5 python")
print(m.group(), m.start(), m.end())
print(m.start() + m.end())
