import asyncio

from app.api.jobs import test_arr
from app.enums import JobStatus
from app.runner.manager import queue_ids


async def worker():
    while True:
        job_id = await queue_ids.get()
        current_job = None
        for job in test_arr:
            if job.job_id == job_id:
                current_job = job
        if current_job is None:
            continue
        current_job.status = JobStatus.RUNNING
        await asyncio.sleep(1)
        current_job.status = JobStatus.COMPLETED
