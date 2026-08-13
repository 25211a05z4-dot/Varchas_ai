from typing import List, Optional, Any, Dict, Union
from pydantic import BaseModel, EmailStr, Field, field_validator


# ==========================================
# AUTH SCHEMAS
# ==========================================

class UserRegister(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    mobile: str = Field(..., min_length=10, max_length=15)
    email: EmailStr
    password: str = Field(..., min_length=4)
    farm_size: float = Field(..., gt=0)
    farm_unit: str = Field(default="acres")
    location: str = Field(..., min_length=2, max_length=200)

    @field_validator("farm_unit")
    @classmethod
    def validate_unit(cls, v):
        unit = v.lower()
        if unit not in ["acres", "hectares"]:
            return "acres"
        return unit


class UserLogin(BaseModel):
    identifier: str = Field(..., min_length=3)  # email or mobile
    password: str = Field(..., min_length=1)


class UserProfileUpdate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    mobile: str = Field(..., min_length=10, max_length=15)
    email: EmailStr
    farm_size: float = Field(..., gt=0)
    farm_unit: str = Field(default="acres")
    location: str = Field(..., min_length=2, max_length=200)


class FarmProfileResponse(BaseModel):
    farm_size: float
    farm_unit: str
    location: str


class UserResponse(BaseModel):
    id: int
    name: str
    mobile: str
    email: str
    farm_size: float
    farm_unit: str
    location: str
    is_complete: bool = True

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


# ==========================================
# FARM ANALYSIS & CROP RECOMMENDATION
# ==========================================

class FarmAnalysisRequest(BaseModel):
    location: str = Field(..., min_length=2, max_length=200)
    land_size: float = Field(..., gt=0, description="Farm size in acres or hectares")
    season: str = Field(..., description="Season: Kharif, Rabi, or Zaid")
    budget: float = Field(..., ge=0, description="Total budget in INR")
    ph: float = Field(..., ge=0.0, le=14.0, description="Soil pH value between 0 and 14")
    nitrogen: float = Field(..., ge=0.0, description="Nitrogen content (N) kg/ha")
    phosphorus: float = Field(..., ge=0.0, description="Phosphorus content (P) kg/ha")
    potassium: float = Field(..., ge=0.0, description="Potassium content (K) kg/ha")
    moisture: float = Field(..., ge=0.0, le=100.0, description="Soil moisture percentage (0-100%)")

    @field_validator("season")
    @classmethod
    def validate_season(cls, v):
        v_clean = v.strip().capitalize()
        if v_clean not in ["Kharif", "Rabi", "Zaid"]:
            raise ValueError("Season must be Kharif, Rabi, or Zaid")
        return v_clean


class SchemeRecommendation(BaseModel):
    name: str
    portal: str
    url: str
    benefit: str
    reason: str


class FarmAnalysisResponse(BaseModel):
    recommended_crop: str
    reason: str
    confidence_score: float
    secondary_crops: List[str]
    farm_data: Dict[str, Any]
    applicable_schemes: List[SchemeRecommendation]
    disclaimer: str = "Prototype agronomic recommendation. Verify agricultural decisions with appropriate local expertise."


# ==========================================
# WEATHER SCHEMAS
# ==========================================

class WeatherResponse(BaseModel):
    location: str
    temperature: float
    feels_like: float
    humidity: int
    wind_speed: float
    rain: float
    condition: str
    icon: str
    alert: str
    source: str = "Live Meteorological Data"


# ==========================================
# MARKET SCHEMAS
# ==========================================

class MarketCropItem(BaseModel):
    crop: str
    emoji: str
    price_per_quintal: float
    price_trend_percent: float
    is_positive_trend: bool
    estimated_cost: float
    expected_revenue: float
    estimated_profit: float
    yield_quintals: float
    note: str


class MarketResponse(BaseModel):
    location: str
    farm_size: float
    farm_unit: str
    crops: List[MarketCropItem]
    total_estimated_cost: float
    total_expected_revenue: float
    total_estimated_profit: float
    is_demo_data: bool = True
    disclaimer: str = "Demo mandi benchmark prices and calculated farm estimates. Not guaranteed future returns."


# ==========================================
# PEST DETECTION SCHEMAS
# ==========================================

class AnalyzePestResponse(BaseModel):
    success: bool = True
    diagnosis: str
    crop: str
    pest_type: str = "Unknown"
    confidence: float
    severity: str
    symptoms: List[str] = Field(default_factory=list)
    recommendation: List[str] = Field(default_factory=list)
    prevention: List[str] = Field(default_factory=list)
    warning: str = "AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert."
    source: str = "FAO Integrated Pest Management Guidelines & ICAR Plant Protection Protocols"
    error: Optional[str] = None
    filename: Optional[str] = None


class PestDetectionResponse(BaseModel):
    prediction: str
    crop: str
    confidence: float
    severity: str
    recommendation: str
    preventive_measures: List[str]
    disclaimer: str = "AI-based image analysis is a prototype and should not replace professional agricultural diagnosis."
    filename: Optional[str] = None


# ==========================================
# GOVERNMENT SCHEMES SCHEMAS
# ==========================================

class GovernmentSchemeItem(BaseModel):
    id: str
    name: str
    short_name: str
    category: str
    benefit: str
    description: str
    portal_name: str
    portal_url: str
    eligibility: str
    is_eligible: bool
    match_reason: str


class SchemesResponse(BaseModel):
    schemes: List[GovernmentSchemeItem]
    farmer_summary: Dict[str, Any]


# ==========================================
# AI CHAT SCHEMAS
# ==========================================

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    farm_context: Optional[Dict[str, Any]] = None


class ChatResponse(BaseModel):
    answer: str
    intent: Optional[str] = None
    suggested_actions: Optional[List[str]] = None
