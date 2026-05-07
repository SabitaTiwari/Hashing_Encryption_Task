from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(
        min_length=6,
        max_length=72
    )


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(
        min_length=6,
        max_length=72
    )


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class LoginResponse(BaseModel):
    message: str
    email: EmailStr


class BcryptDemoRequest(BaseModel):
    password: str = Field(
        min_length=6,
        max_length=72
    )


class BcryptDemoResponse(BaseModel):
    original_password: str
    hash_one: str
    hash_two: str
    are_hashes_same: bool
    does_password_match_hash_one: bool
    does_password_match_hash_two: bool
    important_point: str


class NoteCreateRequest(BaseModel):
    email: EmailStr
    note: str = Field(
        min_length=1
    )


class NoteCreateResponse(BaseModel):
    id: int
    owner_email: EmailStr
    encrypted_note: str
    created_at: datetime
    message: str


class NoteEncryptedResponse(BaseModel):
    id: int
    encrypted_note: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class NoteDecryptResponse(BaseModel):
    id: int
    owner_email: EmailStr
    encrypted_note: str
    decrypted_note: str
    created_at: datetime