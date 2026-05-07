from pydantic import BaseModel
from typing import List

# This is your Data Model
class MoodAnalysis(BaseModel):
    mood: str
    description: str
    intensity: int
    music_recommendations: List[str]
    activity_recommendations: List[str]
    quote: str