from fastapi import FastAPI

from app.routes import patients

app = FastAPI()

app.include_router(
    patients.router,
    prefix="/patients",
    tags=["Patients"]
)


@app.get("/")
def root():
    return {
        "message": "Insurance Fraud Detection API"
    }
    
    
    
   
