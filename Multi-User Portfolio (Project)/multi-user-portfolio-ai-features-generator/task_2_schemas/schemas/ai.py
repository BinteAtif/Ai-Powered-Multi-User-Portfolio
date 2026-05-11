from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class BioGenerateRequest(BaseModel):
    name: str
    role: str
    tagline: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    experience: List[str] = Field(default_factory=list)
    education: Optional[str] = None
    tone: str = "professional"

class BioResponse(BaseModel):
    success: bool
    bio: str
    word_count: int
    generated_at: datetime = Field(default_factory=datetime.utcnow)

class ProjectDescGenerateRequest(BaseModel):
    title: str
    category: str = "AI/ML"
    tech_stack: List[str]
    key_features: List[str] = Field(default_factory=list)
    achievements: List[str] = Field(default_factory=list)
    challenge: Optional[str] = None
    
class ProjectDescResponse(BaseModel):
    """Response model for Project Description Generator"""
    success: bool
    description: str
    word_count: int
    generated_at: datetime = Field(default_factory=datetime.utcnow)

class OptimizationTipsRequest(BaseModel):
    name: str
    role: str
    skills: List[str]
    projects_count: int
    bio: Optional[str] = None
    experience_count: Optional[int] = 0


class OptimizationTipsResponse(BaseModel):
    success: bool
    tips: List[str]
    overall_score: int   # Score out of 100
    generated_at: datetime = Field(default_factory=datetime.utcnow)