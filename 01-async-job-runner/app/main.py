import asyncio
from contextlib import asynccontextmanager

from app.api.jobs import job_router
from app.runner.worker import worker
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    worker_task = asyncio.create_task(worker())
    yield
    worker_task.cancel()

app = FastAPI(lifespan=lifespan)
app.include_router(job_router)
