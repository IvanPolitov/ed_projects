from app import service
from app.enums import JobStatus
from app.runner.manager import queue_ids
from app.schemas import Job, JobCreate
from fastapi import APIRouter, HTTPException

job_router = APIRouter()


@job_router.post("/jobs", tags=["jobs"])
async def create_job(job: JobCreate):
    new_job = service.create_job(job)
    await queue_ids.put(new_job.job_id)
    return {"job": new_job}


@job_router.get("/jobs", tags=["jobs"])
async def read_jobs():
    return {"jobs": service.list_jobs()}


@job_router.get("/jobs/{job_id}", tags=["jobs"])
async def read_job(job_id: int):
    job = service.get_job(job_id)
    if job:
        return {"job": job}
    raise HTTPException(status_code=404, detail="Job not found")


@job_router.post("/jobs/{job_id}/cancel", tags=["jobs"])
async def cancel_job(job_id: int):
    job = service.cancel_job(job_id)
    if job:
            return {"message": 'Job CANCELLED', "job": job}
    raise HTTPException(status_code=404, detail="Job not found")