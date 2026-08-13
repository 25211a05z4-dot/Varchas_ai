from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas
from auth import get_optional_current_user
from services.ai_service import process_chat_message

router = APIRouter(tags=["Varchas AI Agriculture Assistant"])


@router.post("/chat", response_model=schemas.ChatResponse)
async def chat_endpoint(
    request: schemas.ChatRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_optional_current_user)
):
    try:
        farm_ctx = request.farm_context or {}
        if current_user and not farm_ctx:
            profile = db.query(models.FarmProfile).filter(models.FarmProfile.user_id == current_user.id).first()
            farm_ctx = {
                "name": current_user.name,
                "location": profile.location if profile else "",
                "farm_size": profile.farm_size if profile else 1.0,
                "farm_unit": profile.farm_unit if profile else "acres"
            }

        response_data = await process_chat_message(request.message, farm_ctx)

        # Persist conversation
        if current_user:
            chat_record = models.ChatHistory(
                user_id=current_user.id,
                message=request.message,
                answer=response_data["answer"]
            )
            db.add(chat_record)
            db.commit()

        return schemas.ChatResponse(
            answer=response_data["answer"],
            intent=response_data.get("intent", "general"),
            suggested_actions=response_data.get("suggested_actions", [])
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error generating AI response: {str(e)}"
        )
