from pydantic import BaseModel

class AnalyzeRequest(BaseModel):
    api_text: str

class AnalyzeResponse(BaseModel):
    analysis: str