from fastapi import APIRouter, Query, HTTPException, status
import schemas
from services.weather_service import get_weather_for_location

router = APIRouter(tags=["Weather Intelligence"])


@router.get("/weather", response_model=schemas.WeatherResponse)
async def get_weather(location: str = Query(default="Narsapur, Telangana", description="Farm location city and state")):
    try:
        data = await get_weather_for_location(location)
        return schemas.WeatherResponse(**data)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unable to fetch weather telemetry for location '{location}': {str(e)}"
        )
