import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.listings import router as listings_router
from backend.routes.bookings import router as bookings_router
from backend.routes.matching import router as matching_router
from backend.routes.reviews import router as reviews_router
from backend.seed import seed

app = FastAPI(title="Skill Exchange API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_ORIGIN", "http://localhost:3000")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(listings_router)
app.include_router(bookings_router)
app.include_router(matching_router)
app.include_router(reviews_router)

@app.on_event("startup")
def startup_event() -> None:
    seed()
