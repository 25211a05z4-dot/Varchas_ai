import os
import logging
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas
from auth import get_optional_current_user
from services.pest_detector import detect_pest_and_disease

logger = logging.getLogger("varchas.routes.pest")

router = APIRouter(tags=["Pest & Crop Disease Detection"])

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB


@router.post("/analyze-pest", response_model=schemas.AnalyzePestResponse)
async def analyze_pest_endpoint(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_optional_current_user)
):
    """
    Real Computer Vision Leaf Pathology Diagnostic Pipeline:
    1. Validates file presence, format, and size limit.
    2. Sends image to configured Computer Vision service (Cloud Vision AI / Local CV).
    3. Retrieves authoritative FAO/ICAR integrated pest management knowledge.
    4. Handles low confidence & non-plant cases transparently.
    """
    filename = file.filename or "leaf_upload.jpg"
    _, ext = os.path.splitext(filename.lower())

    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported file format '{ext}'. Please upload an image with .jpg, .jpeg, .png, or .webp extension."
        )

    image_bytes = await file.read()
    if len(image_bytes) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file is empty. Please select a valid crop foliage image."
        )
    if len(image_bytes) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Image file exceeds the 10MB size limit. Please upload a compressed photo."
        )

    try:
        result = await detect_pest_and_disease(image_bytes, filename)
    except Exception as e:
        logger.error(f"Pest detection failure: {e}", exc_info=True)
        return schemas.AnalyzePestResponse(
            success=False,
            diagnosis="Analysis Failed",
            crop="Unknown",
            pest_type="Unknown",
            confidence=0.0,
            severity="Unknown",
            symptoms=[],
            recommendation=["The pest detection service encountered an internal error. Please try uploading again with a clear photo."],
            prevention=[],
            warning="Image processing pipeline error. Please retry.",
            source="Varchas Vision Diagnostics",
            error="Pest detection service temporarily unavailable."
        )

    # Persist in SQLite history
    if current_user:
        try:
            pest_record = models.PestAnalysis(
                user_id=current_user.id,
                filename=filename,
                prediction=result["diagnosis"],
                crop=result["crop"],
                confidence=result["confidence"],
                severity=result["severity"],
                recommendation=" | ".join(result["recommendation"])
            )
            db.add(pest_record)
            db.commit()
        except Exception as db_err:
            logger.warning(f"Could not persist pest analysis: {db_err}")

    return schemas.AnalyzePestResponse(
        success=result.get("success", True),
        diagnosis=result["diagnosis"],
        crop=result["crop"],
        pest_type=result.get("pest_type", "Unknown"),
        confidence=result["confidence"],
        severity=result["severity"],
        symptoms=result.get("symptoms", []),
        recommendation=result.get("recommendation", []),
        prevention=result.get("prevention", []),
        warning=result.get("warning", "AI-assisted identification. Confirm uncertain cases with an expert."),
        source=result.get("source", "FAO / ICAR Plant Protection Protocols"),
        filename=filename
    )


# Alias route for backward compatibility
@router.post("/pest-detection")
async def pest_detection_alias(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_optional_current_user)
):
    return await analyze_pest_endpoint(file=file, db=db, current_user=current_user)
