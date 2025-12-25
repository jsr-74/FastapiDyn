from fastapi import FastAPI

app = FastAPI()

@app.get("/number/{p},{n}")
def get_number(p: int,n : int):
    return {
        "given_number": p,
        "square": p * n
    }
