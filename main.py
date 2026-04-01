from fastapi import FastAPI

app = FastAPI(
    title="Demo API",
    version="1.0.0",
    description="Une API simple pour tester OpenAPI"
)

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}