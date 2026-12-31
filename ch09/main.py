from fastapi import FastAPI

app = FastAPI(title="memo api")

@app.get("/")
def root():
    return {"message": "hello"}

@app.get("/memos/{memo_id}")
def read_memo(memo_id: int):
    return {"memo_id": memo_id}

@app.get("/memos")
def list_memos(tag: str | None = None, limit: int = 10):
    return {"tag": tag, "limit": limit}

@app.get("/hello/{name}")
def get_name(name: str, count: int = 1):
    return {"message": "안녕 "*count + name}