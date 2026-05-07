from fastapi import FastAPI

from app.routes import auth, notes


app = FastAPI(
    title="Hashing/Encryption Demo",
    description="Demo project for bcrypt hashing, Fernet encryption, async SQLAlchemy, and Alembic migrations.",
    version="1.0.0",
)


app.include_router(auth.router)
app.include_router(notes.router)


@app.get("/")
async def home():
    return {
        "message": "FastAPI security demo is running.",
        "docs_url": "/docs"
    }