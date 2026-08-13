from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas
from auth import get_optional_current_user
from services.market_service import calculate_market_analytics

router = APIRouter(tags=["Market Mandi Analytics"])


@router.get("/market", response_model=schemas.MarketResponse)
def get_market_analytics(
    location: str = Query(default="Telangana, India"),
    farm_size: float = Query(default=1.0, gt=0),
    farm_unit: str = Query(default="acres"),
    current_user: models.User = Depends(get_optional_current_user),
    db: Session = Depends(get_db)
):
    loc = location
    size = farm_size
    unit = farm_unit

    if current_user:
        profile = db.query(models.FarmProfile).filter(models.FarmProfile.user_id == current_user.id).first()
        if profile:
            if profile.location:
                loc = profile.location
            if profile.farm_size > 0:
                size = profile.farm_size
            if profile.farm_unit:
                unit = profile.farm_unit

    analytics = calculate_market_analytics(loc, size, unit)
    return schemas.MarketResponse(**analytics)
