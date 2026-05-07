from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import SecretNote, User


async def get_user_by_email(
    db: AsyncSession,
    email: str
) -> User | None:
    result = await db.execute(
        select(User).where(User.email == email)
    )

    return result.scalar_one_or_none()


async def create_user(
    db: AsyncSession,
    email: str,
    hashed_password: str
) -> User:
    user = User(
        email=email,
        hashed_password=hashed_password
    )

    db.add(user)

    await db.commit()

    await db.refresh(user)

    return user


async def create_secret_note(
    db: AsyncSession,
    owner_id: int,
    encrypted_note: str
) -> SecretNote:
    note = SecretNote(
        owner_id=owner_id,
        encrypted_note=encrypted_note
    )

    db.add(note)

    await db.commit()

    await db.refresh(note)

    return note


async def get_note_by_id(
    db: AsyncSession,
    note_id: int
) -> SecretNote | None:
    result = await db.execute(
        select(SecretNote).where(SecretNote.id == note_id)
    )

    return result.scalar_one_or_none()


async def get_notes_by_user_id(
    db: AsyncSession,
    user_id: int
) -> list[SecretNote]:
    result = await db.execute(
        select(SecretNote)
        .where(SecretNote.owner_id == user_id)
        .order_by(SecretNote.created_at.desc())
    )

    return list(result.scalars().all())