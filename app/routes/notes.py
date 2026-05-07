from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud, schemas
from app.database import get_db
from app.security import decrypt_text, encrypt_text


router = APIRouter(
    prefix="/notes",
    tags=["Secret Notes"]
)


@router.post(
    "/",
    response_model=schemas.NoteCreateResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_note(
    request: schemas.NoteCreateRequest,
    db: AsyncSession = Depends(get_db)
):
    user = await crud.get_user_by_email(
        db=db,
        email=request.email
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found. Register first."
        )

    encrypted_note = encrypt_text(request.note)

    note = await crud.create_secret_note(
        db=db,
        owner_id=user.id,
        encrypted_note=encrypted_note
    )

    return {
        "id": note.id,
        "owner_email": user.email,
        "encrypted_note": note.encrypted_note,
        "created_at": note.created_at,
        "message": "Note encrypted and stored successfully."
    }


@router.get(
    "/user/{email}",
    response_model=list[schemas.NoteEncryptedResponse]
)
async def get_user_notes(
    email: str,
    db: AsyncSession = Depends(get_db)
):
    user = await crud.get_user_by_email(
        db=db,
        email=email
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    notes = await crud.get_notes_by_user_id(
        db=db,
        user_id=user.id
    )

    return notes


@router.get(
    "/{note_id}",
    response_model=schemas.NoteDecryptResponse
)
async def decrypt_saved_note(
    note_id: int,
    email: str = Query(...),
    db: AsyncSession = Depends(get_db)
):
    user = await crud.get_user_by_email(
        db=db,
        email=email
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    note = await crud.get_note_by_id(
        db=db,
        note_id=note_id
    )

    if not note:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Note not found."
        )

    if note.owner_id != user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="This note does not belong to this user."
        )

    try:
        decrypted_note = decrypt_text(note.encrypted_note)

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not decrypt note."
        )

    return {
        "id": note.id,
        "owner_email": user.email,
        "encrypted_note": note.encrypted_note,
        "decrypted_note": decrypted_note,
        "created_at": note.created_at
    }