from app.enums import JobStatus
from app.runner.manager import queue_ids
from app.schemas import Job, JobCreate
from fastapi import APIRouter, HTTPException

current_id = 1
test_arr = []

job_router = APIRouter()


@job_router.post("/jobs", tags=["jobs"])
async def create_job(job: JobCreate):
    global current_id
    new_job = Job(job_id=current_id, type=job.type, params=job.params)
    current_id += 1
    test_arr.append(new_job)
    await queue_ids.put(new_job.job_id)
    return {"job": new_job}


@job_router.get("/jobs", tags=["jobs"])
def read_jobs():
    return {"jobs": test_arr}


@job_router.get("/jobs/{job_id}", tags=["jobs"])
def read_job(job_id: int):
    for job in test_arr:
        if job.job_id == job_id:
            return {"job": job}
    raise HTTPException(status_code=404, detail="Job not found")


@job_router.post("/jobs/{job_id}/cancel", tags=["jobs"])
def cancel_job(job_id: int):
    for job in test_arr:
        if job.job_id == job_id:
            job.status = JobStatus.CANCELLED
            return {"message": 'Job CANCELLED', "job": job}
    raise HTTPException(status_code=404, detail="Job not found")