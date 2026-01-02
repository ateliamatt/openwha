from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Status": "OpenWHA funcionando en Ubuntu"}
