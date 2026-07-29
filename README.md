# Skill Exchange Marketplace

## Backend

Install dependencies:

```bash
cd c:/Users/varsha/Downloads/skill exchange fronted
python -m pip install -r requirements.txt
```

Initialize and seed the SQLite database:

```bash
cd c:/Users/varsha/Downloads/skill exchange fronted/backend
python seed.py
```

Run FastAPI:

```bash
cd c:/Users/varsha/Downloads/skill exchange fronted/backend
uvicorn main:app --reload --port 8000
```

## Frontend

Install frontend dependencies:

```bash
cd c:/Users/varsha/Downloads/skill exchange fronted
npm install
```

Run Vite:

```bash
cd c:/Users/varsha/Downloads/skill exchange fronted
VITE_API_BASE_URL=http://localhost:8000 npm run dev -- --host 0.0.0.0 --port 3000
```

## Testing checklist

- Create a listing and confirm it persists after restarting the FastAPI server.
- Create a booking and confirm credits are not deducted until the booking is marked completed.
- Mark the booking completed and verify both user rows update in the SQLite database.
- Leave a review and verify the teacher's avg_rating changes in the database.
# Skill Exchange Marketplace

## Backend

Install dependencies:

```bash
cd c:/Users/varsha/Downloads/skill exchange fronted
python -m pip install -r requirements.txt
```

Initialize and seed the SQLite database:

```bash
cd c:/Users/varsha/Downloads/skill exchange fronted
python backend/seed.py
```

Run the API:

```bash
cd c:/Users/varsha/Downloads/skill exchange fronted
uvicorn backend.main:app --reload --port 8000
```

Run the frontend in a second terminal:

```bash
cd c:/Users/varsha/Downloads/skill exchange fronted
npm install
VITE_API_BASE_URL=http://localhost:8000 npm run dev -- --host 0.0.0.0 --port 3000

```
# final URL : http://localhost:3000/


## What to verify

- Create a listing and confirm it persists after restarting the API server.
- Create a booking and verify it stays pending until marked completed.
- Mark a booking completed and confirm credit balances change in the database.
- Submit a review and confirm the teacher's avg_rating updates.
