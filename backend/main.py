import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
import models
from routes import auth, farm, weather, market, pest, schemes, chat

# Initialize SQLite database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="VARCHAS – Agriculture Intelligence Platform",
    description="Unified agriculture intelligence backend for weather telemetry, agronomic crop recommendations, market mandi analytics, computer-vision pest detection, government portals, and AI assistance.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS for local development servers
origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:3000",
    "http://localhost:3000",
    "http://127.0.0.1:8000",
    "http://localhost:8000",
    "http://127.0.0.1:5173",
    "http://localhost:5173",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for hackathon prototype testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth.router)
app.include_router(farm.router)
app.include_router(weather.router)
app.include_router(market.router)
app.include_router(pest.router)
app.include_router(schemes.router)
app.include_router(chat.router)


@app.get("/", tags=["Health"])
def root():
    return {
        "platform": "VARCHAS – Agriculture Intelligence Platform",
        "tagline": "Where Intelligence Meets the Roots of Agriculture",
        "status": "online",
        "documentation": "/docs",
        "features": [
            "Authentication & Profile Management",
            "Realtime Weather & Agro Alerts",
            "Multi-Factor Crop Recommendation (/analyze-farm)",
            "APMC Mandi Market Analytics",
            "Computer Vision Pest & Disease Detection",
            "Government Portals & Schemes (PM-KISAN, PMFBY, e-NAM, Soil Health Card)",
            "Varchas AI Agricultural Assistant"
        ]
    }
