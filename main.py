from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.core.agent import run_signal_scan

app = FastAPI()

# Allow requests from all domains (frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/api/scan")
async def scan(request: Request):
    try:
        result = run_signal_scan()
        return {"status": "success", "details": result}
    except Exception as e:
        return {"status": "error", "message": str(e)}