from fastapi import FastAPI

app = FastAPI()


@app.get("/welcome")
def get_data():
    return {"message": "Hello, World!"}
