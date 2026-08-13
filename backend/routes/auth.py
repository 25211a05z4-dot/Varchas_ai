from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas
from auth import get_password_hash, verify_password, create_access_token, get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication & Profile"])


@router.post("/register", response_model=schemas.Token, status_code=status.HTTP_201_CREATED)
def register(user_in: schemas.UserRegister, db: Session = Depends(get_db)):
    # Check if email or mobile already exists
    existing_email = db.query(models.User).filter(models.User.email == user_in.email.lower()).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email address already exists. Please login instead."
        )

    existing_mobile = db.query(models.User).filter(models.User.mobile == user_in.mobile.strip()).first()
    if existing_mobile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this mobile number already exists. Please login instead."
        )

    # Create user
    user = models.User(
        name=user_in.name.strip(),
        mobile=user_in.mobile.strip(),
        email=user_in.email.lower().strip(),
        password_hash=get_password_hash(user_in.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    # Create farm profile
    farm_profile = models.FarmProfile(
        user_id=user.id,
        farm_size=user_in.farm_size,
        farm_unit=user_in.farm_unit.lower(),
        location=user_in.location.strip()
    )
    db.add(farm_profile)
    db.commit()
    db.refresh(farm_profile)

    # Generate token
    token = create_access_token(data={"sub": str(user.id), "name": user.name, "email": user.email})

    user_resp = schemas.UserResponse(
        id=user.id,
        name=user.name,
        mobile=user.mobile,
        email=user.email,
        farm_size=farm_profile.farm_size,
        farm_unit=farm_profile.farm_unit,
        location=farm_profile.location,
        is_complete=True
    )

    return schemas.Token(access_token=token, token_type="bearer", user=user_resp)


@router.post("/login", response_model=schemas.Token)
def login(login_in: schemas.UserLogin, db: Session = Depends(get_db)):
    identifier = login_in.identifier.strip()
    
    # Try finding by email or mobile
    user = db.query(models.User).filter(
        (models.User.email == identifier.lower()) | (models.User.mobile == identifier)
    ).first()

    if not user or not verify_password(login_in.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email/mobile number or password. Please check your credentials."
        )

    # Fetch farm profile
    farm_profile = db.query(models.FarmProfile).filter(models.FarmProfile.user_id == user.id).first()
    farm_size = farm_profile.farm_size if farm_profile else 1.0
    farm_unit = farm_profile.farm_unit if farm_profile else "acres"
    location = farm_profile.location if farm_profile else ""

    token = create_access_token(data={"sub": str(user.id), "name": user.name, "email": user.email})

    user_resp = schemas.UserResponse(
        id=user.id,
        name=user.name,
        mobile=user.mobile,
        email=user.email,
        farm_size=farm_size,
        farm_unit=farm_unit,
        location=location,
        is_complete=bool(farm_size and location)
    )

    return schemas.Token(access_token=token, token_type="bearer", user=user_resp)


@router.get("/profile", response_model=schemas.UserResponse)
def get_profile(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    farm_profile = db.query(models.FarmProfile).filter(models.FarmProfile.user_id == current_user.id).first()
    return schemas.UserResponse(
        id=current_user.id,
        name=current_user.name,
        mobile=current_user.mobile,
        email=current_user.email,
        farm_size=farm_profile.farm_size if farm_profile else 1.0,
        farm_unit=farm_profile.farm_unit if farm_profile else "acres",
        location=farm_profile.location if farm_profile else "",
        is_complete=bool(farm_profile and farm_profile.farm_size and farm_profile.location)
    )


@router.put("/profile", response_model=schemas.UserResponse)
def update_profile(
    update_in: schemas.UserProfileUpdate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if email is updated and taken
    if update_in.email.lower() != current_user.email.lower():
        existing = db.query(models.User).filter(models.User.email == update_in.email.lower()).first()
        if existing and existing.id != current_user.id:
            raise HTTPException(status_code=400, detail="This email is already in use by another account.")

    # Check if mobile is updated and taken
    if update_in.mobile.strip() != current_user.mobile:
        existing = db.query(models.User).filter(models.User.mobile == update_in.mobile.strip()).first()
        if existing and existing.id != current_user.id:
            raise HTTPException(status_code=400, detail="This mobile number is already in use by another account.")

    current_user.name = update_in.name.strip()
    current_user.mobile = update_in.mobile.strip()
    current_user.email = update_in.email.lower().strip()

    farm_profile = db.query(models.FarmProfile).filter(models.FarmProfile.user_id == current_user.id).first()
    if not farm_profile:
        farm_profile = models.FarmProfile(user_id=current_user.id)
        db.add(farm_profile)

    farm_profile.farm_size = update_in.farm_size
    farm_profile.farm_unit = update_in.farm_unit.lower()
    farm_profile.location = update_in.location.strip()

    db.commit()
    db.refresh(current_user)
    db.refresh(farm_profile)

    return schemas.UserResponse(
        id=current_user.id,
        name=current_user.name,
        mobile=current_user.mobile,
        email=current_user.email,
        farm_size=farm_profile.farm_size,
        farm_unit=farm_profile.farm_unit,
        location=farm_profile.location,
        is_complete=True
    )
