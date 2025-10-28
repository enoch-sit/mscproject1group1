from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import uvicorn

app = FastAPI(
    title="POE Preview Server",
    description="Standalone server for POE itinerary preview page",
    version="1.0.0"
)

# Add CORS middleware - allow all origins for multiple endpoint access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=False,  # Must be False when allow_origins is ["*"]
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Get the directory where this file is located
BASE_DIR = Path(__file__).resolve().parent

@app.get("/")
async def root():
    """Root endpoint - API info"""
    return {
        "message": "POE Preview Server",
        "version": "1.0.0",
        "endpoints": {
            "poe_preview": "/poe-preview",
            "health": "/health",
            "docs": "/docs"
        },
        "streaming_enabled": True
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    poe_preview_path = BASE_DIR / "poe-preview.html"
    return {
        "status": "healthy",
        "poe_preview_exists": poe_preview_path.exists()
    }

@app.get("/poe-preview")
async def serve_poe_preview():
    """Serve the POE preview HTML file"""
    poe_preview_path = BASE_DIR / "poe-preview.html"
    if not poe_preview_path.exists():
        return {
            "error": "File not found",
            "message": "poe-preview.html not found in the directory"
        }
    return FileResponse(
        poe_preview_path,
        media_type="text/html",
        headers={
            "Cache-Control": "no-cache, must-revalidate",
            "X-Content-Type-Options": "nosniff"
        }
    )

if __name__ == "__main__":
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8001,
        log_level="info",
        access_log=True
    )
