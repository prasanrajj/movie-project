# Initial Setup After Cloning

## Frontend Setup

Open a terminal in the project folder:

```bash
cd frontend
npm install
```

Create a `.env` file inside the `frontend` folder:

```text
frontend/.env
```

Add the OMDb API key:

```env
VITE_OMDB_API_KEY=your_omdb_api_key
```

Start the React frontend:

```bash
npm run dev
```

The frontend will normally run at:

```text
http://localhost:5173
```

---

## Backend Setup

Open a **second terminal**.

From the project root:

```bash
cd backend
```

Install the required Python packages:

```bash
pip install fastapi uvicorn sqlalchemy pydantic
```

Initialize the SQLite database:

```bash
python init_db.py
```

Start the FastAPI backend:

```bash
python -m uvicorn main:app --reload
```

The backend will normally run at:

```text
http://127.0.0.1:8000
```

---

## Run Both

### Terminal 1 — Frontend

```bash
cd frontend
npm install
npm run dev
```

### Terminal 2 — Backend

```bash
cd backend
python init_db.py
python -m uvicorn main:app --reload
```

Then open the frontend URL shown by Vite.

## Important Notes

- Create `frontend/.env` manually after cloning.
- Add a valid OMDb API key to `frontend/.env`.
- Do not commit the `.env` file.
- The SQLite database (`*.db`) is not included in the repository.
- Run `python init_db.py` to create the database tables locally.
- Run `npm install` before starting the frontend.
