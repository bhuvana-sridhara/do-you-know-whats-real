from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Do You Know What's Real? API is running."}
