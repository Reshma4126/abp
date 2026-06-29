from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

import asyncio
from contextlib import asynccontextmanager

from app.api.routes_abp import router as abp_router
from app.engine.simulation_engine import simulation_engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    await simulation_engine.start()
    yield
    await simulation_engine.stop()

app = FastAPI(
    title="Healthcare Simulation Monitor API",
    description="Simulation-only backend for ABP waveform generation and streaming.",
    version="0.2.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(abp_router)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_, exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": jsonable_encoder(exc.errors())})


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Healthcare Simulation Monitor API is running"}
