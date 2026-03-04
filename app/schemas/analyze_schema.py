from pydantic import BaseModel
from typing import List

class AnalyzeRequest(BaseModel):
    api_text: str

class AnalyzeResponse(BaseModel):
    analysis: str

class Issue(BaseModel):
    category: str
    description: str
    severity: str

class AnalysisResult(BaseModel):
    rest_score: int
    security_score: int
    issues: List[Issue]
    suggestions: List[str]