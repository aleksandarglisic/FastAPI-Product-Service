## Setup

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd PM-Task
```


2. **Create and activate a virtual environment**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate
```
3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Create a .env file in the project root with the database URL (or rename .env.example):**
```bash
DATABASE_URL=sqlite:///./products.db
```
5. **Run Alembic migration**
```bash
alembic upgrade head
```
6. **Run the App**
```bash
uvicorn app.main:app --reload
```

## Tests
**Run the test command**
```bash
pytest -v
```