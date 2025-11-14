from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.routes import translate, tts
import os

app = FastAPI(
    title="Sign Language Translation API",
    description="Backend API for text-to-sign language translation",
    version="1.0.0"
)

# CORS configuration - adjust origins for production
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:3000",  # Alternative frontend port
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files directory for serving videos
# Videos will be accessible at http://localhost:8000/static/videos/filename.mp4
static_dir = os.path.join(os.path.dirname(__file__), "..", "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

# Include routers
app.include_router(translate.router, prefix="/api", tags=["translate"])
app.include_router(tts.router, prefix="/api", tags=["tts"])


@app.get("/")
async def root():
    return {"message": "Sign Language Translation API", "status": "running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

