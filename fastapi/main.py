from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "I'm THOUNG Ratha"}

@app.post("/")
def read_root(name: str, age: int):
    return {"name": name, "age": age}

