# Q1. 다음 코드의 결과를 예상합니다. (먼저 예상을 주석으로 적고, 그다음 실행해서 확인)

a = "Life is too short, you need python"
if "wife" in a: print("wife")
elif "python" in a and "you" not in a: print("python")
elif "shirt" not in a: print("shirt")
elif "need" in a: print("need")
else: print("none")

# 예상: wife shirt need
# 이유: 첫번째 if 에는 wife가 있어서 출력, 두번째 elif 에 python은 있지만 you가 있어서 x
# 세번째 elif에 shirt가 안들어 있어서 shirt, 네번째 elif에 need가 있어서 need 출력 


# 아.. 잘못봤나봐.. 헷가닥 했네 .. 여기서 충족하는 조건은 3번째 4번째 조건인데.. if elif else 는 한 묶음이니 3번째 조건 출력후 탈출이구나 .. 
# 정답은 shirt