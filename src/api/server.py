from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from src.api.routes import router
import os
from pathlib import Path

app = FastAPI(title="Maddy Deep Agent")

app.include_router(router)
from src.api.openai import router as openai_router
app.include_router(openai_router)

# Ensure static directory exists
static_dir = Path(__file__).parent / "static"
static_dir.mkdir(parents=True, exist_ok=True)



# Mount static files
app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=1055)
