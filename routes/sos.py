from fastapi import APIRouter

router = APIRouter()

@router.post("/api/sos")
def trigger_sos():
    return {"status": "SOS endpoint working"}