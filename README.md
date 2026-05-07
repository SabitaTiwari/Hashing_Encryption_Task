# FastAPI Hashing and Encryption Demo

This is a learning project built with FastAPI.

It demonstrates:

- bcrypt salted password hashing
- password verification during login
- Fernet encryption and decryption
- async SQLAlchemy database access
- Alembic manual migration

## Project Structure

```text
app/
├── main.py
├── config.py
├── database.py
├── models.py
├── schemas.py
├── security.py
├── crud.py
└── routes/
    ├── auth.py
    └── notes.py

Technologies Used
FastAPI
SQLAlchemy async
SQLite
Alembic
bcrypt
cryptography Fernet
Pydantic settings

 Setup Instructions
1. Clone the repository
git clone your_repository_url
cd Hash_Encrypt_demo

2. Create virtual environment
python -m venv venv

3. Activate virtual environment

Windows:
venv\Scripts\activate

macOS/Linux:
source venv/bin/activate

4. Install dependencies
pip install -r requirements.txt

5. Create .env file
Copy .env.example to .env.

Windows:
copy .env.example .env

macOS/Linux:
cp .env.example .env

6. Generate Fernet key
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

Paste the generated key into .env:
DATABASE_URL=sqlite+aiosqlite:///./security_demo.db
FERNET_KEY=your_generated_key_here
BCRYPT_ROUNDS=12

7. Run Alembic migration
alembic upgrade head

8. Run FastAPI app
uvicorn app.main:app --reload

Open Swagger docs:

http://127.0.0.1:8000/docs