1. Create venv and install:
python -m venv venv
source venv/bin/activate # Windows: .\venv\Scripts\activate
pip install -r requirements.txt


2. Copy .env.example to .env and set GEMINI_API_KEY


3. Run server:
uvicorn app.main:app --reload --port 8000