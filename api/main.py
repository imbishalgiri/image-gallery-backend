from fastapi import FastAPI
from contextlib import asynccontextmanager

from core.db import Base, engine
from api.routers import images, search
from services.embeddings import CLIPEmbedder
from services.vector_index import ImageIndex


async def init_models():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


GLOBAL_EMBEDDER = CLIPEmbedder()
GLOBAL_VECTOR_INDEX = ImageIndex()


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_models()
    search_router = search.create_router(
        embedder=GLOBAL_EMBEDDER,
        index=GLOBAL_VECTOR_INDEX,
    )
    await search_router.initialize_index()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title="Vector Image API",
        version="0.1.0",
        lifespan=lifespan,  
    )

    app.include_router(
        images.create_router(
            embedder=GLOBAL_EMBEDDER,
            vector_index=GLOBAL_VECTOR_INDEX
        )
    )

    app.include_router(
        search.create_router(
            embedder=GLOBAL_EMBEDDER,
            index=GLOBAL_VECTOR_INDEX
        )
    )

    return app


app = create_app()
