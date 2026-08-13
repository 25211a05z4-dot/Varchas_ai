from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas
from auth import get_optional_current_user
from services.crop_service import recommend_crop

router = APIRouter(tags=["Farm Analysis & Crop Recommendation"])


@router.post("/analyze-farm", response_model=schemas.FarmAnalysisResponse)
def analyze_farm(
    farm_in: schemas.FarmAnalysisRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_optional_current_user)
):
    try:
        recommendation_data = recommend_crop(farm_in)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during farm condition evaluation: {str(e)}"
        )

    # Persist analysis history if user is logged in
    if current_user:
        analysis_record = models.CropAnalysis(
            user_id=current_user.id,
            location=farm_in.location,
            land_size=farm_in.land_size,
            season=farm_in.season,
            budget=farm_in.budget,
            ph=farm_in.ph,
            nitrogen=farm_in.nitrogen,
            phosphorus=farm_in.phosphorus,
            potassium=farm_in.potassium,
            moisture=farm_in.moisture,
            recommended_crop=recommendation_data["recommended_crop"],
            reason=recommendation_data["reason"]
        )
        db.add(analysis_record)
        db.commit()

    return schemas.FarmAnalysisResponse(
        recommended_crop=recommendation_data["recommended_crop"],
        reason=recommendation_data["reason"],
        confidence_score=recommendation_data["confidence_score"],
        secondary_crops=recommendation_data["secondary_crops"],
        farm_data=recommendation_data["farm_data"],
        applicable_schemes=recommendation_data["applicable_schemes"],
        disclaimer=recommendation_data["disclaimer"]
    )
