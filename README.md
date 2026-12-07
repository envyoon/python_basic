# python_basic

파이썬 학습 실습 코드. 장별 폴더(`ch01`, `ch02`, ...)로 나눈다.

## 다른 PC에서 시작하기

```bash
git clone <저장소 주소> ~/dev/my-app/python_basic
cd ~/dev/my-app/python_basic
python3 --version        # 3.10 이상
```

09장부터는 장 폴더 안에서 가상 환경을 만든다. `.venv` 는 커밋하지 않고 PC마다 새로 만든다.

```bash
cd ch09
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

패키지를 새로 설치했으면 `pip freeze > requirements.txt` 로 목록을 갱신해 커밋한다.
