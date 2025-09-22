from fastapi import FastAPI

app = FastAPI(debug=True)

@app.get("/ping")
async def root():
    return {"message": "pong"}
