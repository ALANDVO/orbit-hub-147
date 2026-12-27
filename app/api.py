from fastapi import FastAPI

app = FastAPI(
    title="orbit-hub-147 TxGuard Integration",
    description="Minimal TxGuard health check and status endpoint",
    version="0.1.0",
)


@app.get("/health", include_in_schema=False)
async def health():
    """Health check endpoint."""
    return {"status": "ok"}


@app.get("/txguard/status")
async def txguard_status():
    """TxGuard integration status endpoint."""
    return {
        "service": "TxGuard",
        "status": "operational",
        "description": "Pre-execution Web3 transaction safety firewall",
    }
