from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas
from auth import get_optional_current_user
from services.schemes_service import get_applicable_schemes

router = APIRouter(tags=["Government Portals & Schemes"])


@router.get("/schemes", response_model=schemas.SchemesResponse)
def get_schemes(
    farm_size: float = Query(default=1.0, gt=0),
    farm_unit: str = Query(default="acres"),
    location: str = Query(default="Telangana, India"),
    budget: float = Query(default=50000.0, ge=0),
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

    data = get_applicable_schemes(size, unit, loc, budget)
    return schemas.SchemesResponse(**data)
