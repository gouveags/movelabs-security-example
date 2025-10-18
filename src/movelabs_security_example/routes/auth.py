from fastapi import APIRouter, Depends, HTTPException, status

from movelabs_security_example.core.dependencies import get_current_user
from movelabs_security_example.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from movelabs_security_example.db import db
from movelabs_security_example.models.auth import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
)
from movelabs_security_example.models.user import User, UserInDB, UserResponse

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/login", response_model=TokenResponse)
def login(credentials: LoginRequest):
    user = db.get_user(credentials.username)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )

    if not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )

    if user.disabled:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is disabled",
        )

    access_token = create_access_token({"sub": user.username})
    return TokenResponse(access_token=access_token)


@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def register(user_data: RegisterRequest):
    existing_user = db.get_user(user_data.username)

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists",
        )

    hashed_password = hash_password(user_data.password)
    new_user = UserInDB(
        username=user_data.username,
        email=user_data.email,
        full_name=user_data.full_name,
        hashed_password=hashed_password,
        disabled=False,
    )

    db.create_user(new_user)

    return UserResponse(
        username=new_user.username,
        email=new_user.email,
        full_name=new_user.full_name,
    )


@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    return UserResponse(
        username=current_user.username,
        email=current_user.email,
        full_name=current_user.full_name,
    )
