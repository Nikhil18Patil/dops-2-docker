from fastapi import FastAPI
import uvicorn


app= FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/success")
def read_success():
    return {"message": "This is a successful response"}

@app.get("/failt")
def read_success():
    return {"message": "This is a fail response"}



if __name__ == "__main__":
    uvicorn.run(app, host='0.0.0.0', port=8000)