# Q5. `a = "a:b:c:d"` 를 `replace` 로 `"a#b#c#d"` 로 바꿉니다.

a = "a:b:c:d"

a = a.replace(":" , "#")

#print(a.replace(":" , "#"));

print(a)

# js 의 replace 같은 경우에는 첫 번째의 요소만 변경을 한다.
# 그래서 전체를 바꾸려면 replaceAll 을 하여야 함. 

# python 의 replace는 전체를 변경한다.
# js처럼 쓰려면 replace("a","b",1) 이런식으로 숫자를 기입하면 됨 . 