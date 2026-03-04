from fastapi import APIRouter
from app.schemas.analyze_schema import AnalyzeRequest, AnalyzeResponse
from app.services.llm_service import analyze_api

router = APIRouter()

@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest):
    result = analyze_api(request.api_text)
    return result