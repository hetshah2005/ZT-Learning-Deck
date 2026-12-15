from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, Zignuts"}

# Run directly, no separate project scaffolding step:
#   uvicorn main:app --reload