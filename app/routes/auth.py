from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud, schemas
from app.database import get_db
from app.security import hash_password, verify_password


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/bcrypt-demo",
    response_model=schemas.BcryptDemoResponse
)
async def bcrypt_demo(
    request: schemas.BcryptDemoRequest
):
    try:
        hash_one = hash_password(request.password)
        hash_two = hash_password(request.password)

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password is too long for bcrypt."
        )

    return {
        "original_password": request.password,
        "hash_one": hash_one,
        "hash_two": hash_two,
        "are_hashes_same": hash_one == hash_two,
        "does_password_match_hash_one": verify_password(
            request.password,
            hash_one
        ),
        "does_password_match_hash_two": verify_password(
            request.password,
            hash_two
        ),
        "important_point": "bcrypt creates different hashes for the same password because it uses a random salt."
    }


@router.post(
    "/register",
    response_model=schemas.UserResponse,
    status_code=status.HTTP_201_CREATED
)
async def register_user(
    request: schemas.RegisterRequest,
    db: AsyncSession = Depends(get_db)
):
    existing_user = await crud.get_user_by_email(
        db=db,
        email=request.email
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already exists."
        )

    try:
        hashed_password = hash_password(request.password)

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password is too long for bcrypt."
        )

    user = await crud.create_user(
        db=db,
        email=request.email,
        hashed_password=hashed_password
    )

    return user


@router.post(
    "/login",
    response_model=schemas.LoginResponse
)
async def login_user(
    request: schemas.LoginRequest,
    db: AsyncSession = Depends(get_db)
):
    user = await crud.get_user_by_email(
        db=db,
        email=request.email
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password."
        )

    is_password_correct = verify_password(
        plain_password=request.password,
        hashed_password=user.hashed_password
    )

    if not is_password_correct:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password."
        )

    return {
        "message": "Login successful.",
        "email": user.email
    }