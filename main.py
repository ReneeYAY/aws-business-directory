from fastapi import FastAPI

app = FastAPI()

businesses = [
    {
        "id": 1,
        "name": "River Town Coffee",
        "category": "Cafe",
        "description": "Local coffee shop near the river"
    },
    {
        "id": 2,
        "name": "Hill Country Kids Gym",
        "category": "Kids",
        "description": "Indoor play and gymnastics for kids"
    }
]

@app.get("/")
def read_root():
    return {"message": "Welcome to the Local Business Directory"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/businesses")
def get_businesses():
    return businesses
