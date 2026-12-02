import logging
from contextlib import asynccontextmanager

from dotenv import load_dotenv
load_dotenv()                                   # before any app import (Langfuse reads env)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.routes import health, chat
from app.db.pool import open_pools, close_pools
from app.memory.checkpointer import get_checkpointer
from app.graph.builder import build_graph
from app.observability.tracing import langfuse

logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await open_pools()
    app.state.graph = build_graph().compile(checkpointer=await get_checkpointer())
    yield
    langfuse.flush()
    await close_pools()


app = FastAPI(
    title="Bolx Chatbot API",
    version="1.0.0",
    description="API for Bolx Chatbot",
    lifespan=lifespan,                          # ← this was missing
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # your React/.NET origins
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api/v1")
app.include_router(chat.router, prefix="/api/v1")