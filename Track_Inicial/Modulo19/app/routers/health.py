from fastapi import APIRouter

router = APIRouter()

@router.get("/health", tags=["Health"])
def healt_check():
    return {"status": "ok"}