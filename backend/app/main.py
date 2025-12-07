from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .schemas import GenerateRequest, GenerateResponse
from .services import generate_requests
app = FastAPI(title="QA Test Data Generator")
origins = [
    "http://localhost",
    "http://localhost:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/generate",response_model=GenerateResponse)
def generate_data(payload: GenerateRequest):
    try:
        data = generate_requests(payload.dataset_type, payload.count)
        return GenerateResponse(dataset_type=payload.dataset_type, count=payload.count, data=data)
    except Exception as e:
        return {"error": str(e)}
