import asyncio

from app.enums import JobStatus
from app.runner.manager import queue_ids
from app.service import get_job


async def worker():
    while True:
        job_id = await queue_ids.get()
        current_job = get_job(job_id)
        if current_job is None:
            continue
        if current_job.status != JobStatus.CANCELLED:
            current_job.status = JobStatus.RUNNING
            await asyncio.sleep(1)
            if current_job.status != JobStatus.CANCELLED:
                current_job.status = JobStatus.COMPLETED
