
from pydantic import BaseModel
from typing import List, Literal


class MarketInsight(BaseModel):
    insight: str
    confidence: Literal["High", "Medium", "Low"]
    job_count: int


class MarketReport(BaseModel):
    summary: str
    insights: List[MarketInsight]
    recommendations: List[str]
    outlook: Literal["Favourable", "Competitive", "Hard to fill"]
    outlook_reason: str
    run_notes: List[str]