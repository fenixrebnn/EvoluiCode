from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.api.routes import router

ROOT_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = ROOT_DIR / "frontend"

app = FastAPI(
    title="EvoluiCode API",
    description="Backend da plataforma educacional EvoluiCode.",
    version="1.0.0",
)

app.include_router(router)


@app.get("/", include_in_schema=False)
async def home():
    return FileResponse(FRONTEND_DIR / "index.html")


# Disponibiliza arquivos estáticos do frontend.
app.mount("/", StaticFiles(directory=FRONTEND_DIR), name="frontend")
